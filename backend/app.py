"""CivicSense AI - lean working core. Run: see README notes in chat."""
import os, re, json, shutil, math, sqlite3, hashlib, secrets, smtplib, uuid, time
from datetime import datetime, timezone
from email.message import EmailMessage
from functools import wraps
from pathlib import Path
import click
from flask import (Flask, g, request, session, redirect, flash, abort,
                   render_template, send_from_directory, jsonify)
from jinja2 import DictLoader
from werkzeug.security import generate_password_hash, check_password_hash

BASE = os.path.dirname(os.path.abspath(__file__))
DB = os.getenv("CIVIC_DB", os.path.join(BASE, "civicsense.db"))
UP = os.getenv("CIVIC_UPLOADS", os.path.join(BASE, "uploads")); os.makedirs(UP, exist_ok=True)
SLA_DAYS = int(os.getenv("SLA_DAYS", "7"))  # placeholder: set the municipality's approved deadline

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY") or secrets.token_hex(32)
app.config.update(SESSION_COOKIE_HTTPONLY=True, SESSION_COOKIE_SAMESITE="Lax",
                  SESSION_COOKIE_SECURE=os.getenv("PRODUCTION") == "1",
                  MAX_CONTENT_LENGTH=50 * 1024 * 1024)

# ---------------- helpers ----------------
def db():
    if "db" not in g:
        g.db = sqlite3.connect(DB); g.db.row_factory = sqlite3.Row
    return g.db
def q(sql, *a): return db().execute(sql, a)
@app.teardown_appcontext
def close(_):
    d = g.pop("db", None)
    if d: d.close()

SCHEMA = """
CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY, name TEXT, email TEXT UNIQUE, pw TEXT, role TEXT, created TEXT, lang TEXT DEFAULT 'en', theme TEXT DEFAULT 'light');
CREATE TABLE IF NOT EXISTS complaints(id INTEGER PRIMARY KEY, ref TEXT UNIQUE, user_id INT, descr TEXT, loc TEXT,
 lat REAL, lng REAL, cat TEXT, sev TEXT, status TEXT, file TEXT, sha TEXT, flag TEXT, cluster_id INT, worker_id INT,
 created TEXT, dispatched TEXT, started TEXT, completed TEXT);
CREATE TABLE IF NOT EXISTS history(id INTEGER PRIMARY KEY, complaint_id INT, actor INT, action TEXT, at TEXT);
CREATE TABLE IF NOT EXISTS analysis_hist(id INTEGER PRIMARY KEY, complaint_id INT, at TEXT, actor INT, trigger TEXT, score INT, level TEXT, factors TEXT, expl TEXT, method TEXT);
CREATE TABLE IF NOT EXISTS audit(id INTEGER PRIMARY KEY, actor INT, action TEXT, entity TEXT, entity_id INT, meta TEXT, at TEXT);
CREATE TABLE IF NOT EXISTS dup_sugg(id INTEGER PRIMARY KEY, new_id INT, cand_id INT, conf REAL, detail TEXT, status TEXT DEFAULT 'PENDING', created TEXT);
CREATE TABLE IF NOT EXISTS outbox(id INTEGER PRIMARY KEY, to_addr TEXT, subject TEXT, body TEXT, status TEXT, created TEXT);
CREATE TABLE IF NOT EXISTS priority_overrides(id INTEGER PRIMARY KEY, complaint_id INT, actor INT, old_level TEXT, new_level TEXT, reason TEXT, ai_baseline_score INT, ai_baseline_level TEXT, at TEXT);
"""
def now(): return datetime.now(timezone.utc).isoformat(timespec="seconds")
def days(ts, end=None):
    if not ts: return 0.0
    e = datetime.fromisoformat(end) if end else datetime.now(timezone.utc)
    return round((e - datetime.fromisoformat(ts)).total_seconds() / 86400, 1)

def me():
    return q("SELECT * FROM users WHERE id=?", session["uid"]).fetchone() if "uid" in session else None
def need(*roles):
    def deco(f):
        @wraps(f)
        def w(*a, **k):
            u = me()
            if not u or u["role"] not in roles: return redirect("/")
            g.user = u; return f(*a, **k)
        return w
    return deco

def csrf():
    session.setdefault("_csrf", secrets.token_hex(16)); return session["_csrf"]
app.jinja_env.globals["csrf"] = csrf
@app.before_request
def check_csrf():
    if request.method == "POST" and request.headers.get("X-CSRF-Token") != session.get("_csrf") and request.form.get("_csrf") != session.get("_csrf"):
        abort(400, "Bad CSRF token")

FAILS = {}
def throttled(key):
    t = [x for x in FAILS.get(key, []) if time.time() - x < 600]; FAILS[key] = t; return len(t) >= 5

# ---------------- email ----------------
def notify(to, subject, body):
    cur = q("INSERT INTO outbox(to_addr,subject,body,status,created) VALUES(?,?,?,?,?)", to, subject, body, "QUEUED", now())
    oid, status = cur.lastrowid, "NOT_SENT_SMTP_NOT_CONFIGURED"
    if os.getenv("SMTP_HOST"):
        try:
            m = EmailMessage(); m["Subject"] = re.sub(r"[\r\n]", " ", subject)
            m["From"] = os.getenv("SMTP_FROM", os.getenv("SMTP_USER", "")); m["To"] = to; m.set_content(body)
            with smtplib.SMTP(os.environ["SMTP_HOST"], int(os.getenv("SMTP_PORT", "587")), timeout=10) as s:
                s.starttls(); s.login(os.environ["SMTP_USER"], os.environ["SMTP_PASS"]); s.send_message(m)
            status = "SENT"
        except Exception as e: status = "FAILED: " + str(e)[:150]
    q("UPDATE outbox SET status=? WHERE id=?", status, oid)

# ---------------- classification / duplicates / priority ----------------
from analysis import (classify, sentiment, severity, prio, dist, norm, personal, dup_score, ALL_CATS, OTHER, DUP_HIGH, DUP_MED, SEV_ORDER, sla_for)
def members(cid): return q("SELECT * FROM complaints WHERE id=? OR cluster_id=? ORDER BY id", cid, cid).fetchall()
def log(cid, action): q("INSERT INTO history(complaint_id,actor,action,at) VALUES(?,?,?,?)", cid, session.get("uid"), action, now())

def audit(action, entity, eid, meta=""):
    q("INSERT INTO audit(actor,action,entity,entity_id,meta,at) VALUES(?,?,?,?,?,?)", session.get("uid"), action, entity, eid, str(meta)[:500], now())

def recalc(cid, trigger="auto"):
    """Recompute and STORE the AI baseline priority."""
    c = q("SELECT * FROM complaints WHERE id=?", cid).fetchone(); ms = members(cid)
    try:
        sev = max((severity(m["descr"]) for m in ms), key=SEV_ORDER.index)
        r = prio(" ".join(m["descr"] for m in ms), sev, len({m["user_id"] for m in ms}), days(c["created"], c["completed"]), sla_for(c["cat"]))
        meth = (c["cat_conf"] is not None and "category score %.2f" % c["cat_conf"] or "") + "; rule-weighted priority"
        q("UPDATE complaints SET sev=?,prio_score=?,prio_level=?,prio_factors=?,prio_expl=?,analysis_status='OK',analysis_at=? WHERE id=? OR cluster_id=?",
          sev, r["score"], r["level"], json.dumps(r["factors"]), r["explanation"], now(), cid, cid)
        q("INSERT INTO analysis_hist(complaint_id,at,actor,trigger,score,level,factors,expl,method) VALUES(?,?,?,?,?,?,?,?,?)", cid, now(), session.get("uid") if request else None, trigger, r["score"], r["level"], json.dumps(r["factors"]), r["explanation"], meth)
    except Exception as e:
        app.logger.error("priority analysis failed for %s: %s", cid, e)
        q("UPDATE complaints SET analysis_status=? WHERE id=?", "FAILED: " + str(e)[:120], cid)

def create_complaint(u, d, cat):
    cand = dict(descr=d["descr"], cat=cat, lat=d["lat"], lng=d["lng"], loc=d["loc"], created=now()); best = None
    for r in q("SELECT * FROM complaints WHERE cluster_id IS NULL AND status!='COMPLETED'").fetchall():
        sc = dup_score(cand, dict(r)); best = (r, sc) if best is None or sc["conf"] > best[1]["conf"] else best
    link = best[0]["id"] if best and best[1]["conf"] >= DUP_HIGH and best[1]["auto_ok"] else None
    flag = "Identical file already submitted earlier (may be a genuine repeat, not proof of fraud)" if q("SELECT 1 FROM complaints WHERE sha=?", d["sha"]).fetchone() else None
    if d["pred"][0] == OTHER: flag = (flag + "; " if flag else "") + "Low-confidence category: needs administrative review"
    sn = sentiment(d["descr"])
    cur = q("""INSERT INTO complaints(user_id,descr,loc,lat,lng,cat,sev,status,file,sha,flag,cluster_id,created,user_cat,pred_cat,cat_conf,sentiment,sent_score,sent_expl,fmt_addr,locality,city,postal,gps_acc)
               VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""", u["id"], d["descr"], d["loc"], d["lat"], d["lng"], cat, severity(d["descr"]), "SUBMITTED", d["file"], d["sha"], flag, link,
              cand["created"], d["ucat"], d["pred"][0], d["pred"][1], sn["label"], sn["score"], sn["expl"], d["fmt"], d["locality"], d["city"], d["postal"], d["acc"])
    nid = cur.lastrowid; ref = f"CIV-{datetime.now().year}-{nid:06d}"
    q("UPDATE complaints SET ref=? WHERE id=?", ref, nid)
    if link: q("UPDATE complaints SET status=(SELECT status FROM complaints WHERE id=?) WHERE id=?", link, nid)
    elif best and best[1]["conf"] >= DUP_MED:
        q("INSERT INTO dup_sugg(new_id,cand_id,conf,detail,created) VALUES(?,?,?,?,?)", nid, best[0]["id"], best[1]["conf"], json.dumps(best[1]), now())
    recalc(link or nid, "submission"); log(nid, "Submitted"); audit("SUBMIT", "complaint", nid, f"cat={cat} ai={d['pred'][0]} linked={link}"); db().commit()
    notify(u["email"], f"Nagara Seva - Complaint Successfully Registered: {ref}",
           f"Hello {u['name']},\n\nYour complaint {ref} ({cat}) at {d['loc']} has been registered with Nagara Seva. It will be reviewed and handled according to municipal urgency. You will get email updates as the status changes.\n")
    db().commit(); return ref, bool(link)

MAGIC = {"jpg": lambda b: b[:3] == b"\xff\xd8\xff", "jpeg": lambda b: b[:3] == b"\xff\xd8\xff",
         "png": lambda b: b[:4] == b"\x89PNG", "mp4": lambda b: b[4:8] == b"ftyp", "mov": lambda b: b[4:8] == b"ftyp"}

# ---------------- auth ----------------
def login_view(roles, title, home):
    if request.method == "POST":
        ip = request.remote_addr
        if throttled(ip): flash("Too many attempts. Try again in 10 minutes."); return render_template("login", title=title)
        u = q("SELECT * FROM users WHERE email=?", request.form["email"].strip().lower()).fetchone()
        if u and u["role"] in roles and check_password_hash(u["pw"], request.form["password"]):
            session.clear()
            session["uid"] = u["id"]
            if "lang" in u.keys() and u["lang"]:
                session["lang"] = u["lang"]
            if "theme" in u.keys() and u["theme"]:
                session["theme"] = u["theme"]
            return redirect(home)
        FAILS.setdefault(ip, []).append(time.time()); flash("Invalid email or password.")
    return render_template("login", title=title)

@app.route("/")
def index():
    u = me()
    if u: return redirect({"CITIZEN": "/citizen", "COMMISSIONER": "/commissioner"}.get(u["role"], "/staff"))
    r = q("SELECT COUNT(*) t, SUM(cluster_id IS NULL) u, SUM(cluster_id IS NULL AND status='COMPLETED') d FROM complaints").fetchone()
    t, u_, d = r["t"] or 0, r["u"] or 0, r["d"] or 0
    return render_template("index", st=dict(reports=t, unique=u_, done=d, pct=round(100 * d / u_) if u_ else 0))

@app.route("/track")
def public_track():
    """Public complaint tracker — no login required. Citizens only see status and SLA, NO priority."""
    ref = request.args.get("ref", "").strip().upper()
    result = None
    if ref:
        c = q("SELECT * FROM complaints WHERE ref=?", ref).fetchone()
        if c:
            canon = c["cluster_id"] or c["id"]
            ms = members(canon)
            age = days(c["created"], c["completed"])
            sla_state = "met" if c["status"] == "COMPLETED" and age <= SLA_DAYS else "late" if c["status"] == "COMPLETED" else "overdue" if age > SLA_DAYS else "ok"
            result = dict(ref=c["ref"], cat=c["cat"], status=c["status"], loc=c["loc"],
                          submitted=c["created"][:10],
                          linked=bool(c["cluster_id"]), n=len(ms), sla=(sla_state, f"{abs(SLA_DAYS - age):.1f}", SLA_DAYS))
        else:
            result = "not_found"
    return render_template("public_track", ref=ref, result=result)

@app.route("/login", methods=["GET", "POST"])
def login(): return login_view(("CITIZEN",), "Citizen login", "/citizen")
@app.route("/staff/login", methods=["GET", "POST"])
def staff_login(): return login_view(("ADMIN", "WORKER"), "Municipal staff login", "/staff")
@app.route("/commissioner/login", methods=["GET", "POST"])
def comm_login(): return login_view(("COMMISSIONER",), "Commissioner login", "/commissioner")
@app.route("/logout", methods=["POST"])
def logout(): session.clear(); return redirect("/")

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        f, email = request.form, request.form.get("email", "").strip().lower()
        err = None
        if not f.get("name", "").strip(): err = "Name is required."
        elif not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email): err = "Enter a valid email."
        elif len(f["password"]) < 8 or not re.search(r"\d", f["password"]) or not re.search(r"[A-Za-z]", f["password"]): err = "Password needs 8+ characters with letters and a digit."
        elif f["password"] != f["confirm"]: err = "Passwords do not match."
        elif not f.get("terms"): err = "Please accept the terms."
        elif q("SELECT 1 FROM users WHERE email=?", email).fetchone(): err = "Email already registered."
        if err: flash(err)
        else:
            q("INSERT INTO users(name,email,pw,role,created) VALUES(?,?,?,?,?)", f["name"].strip(), email, generate_password_hash(f["password"]), "CITIZEN", now())
            db().commit(); flash("Account created. Please log in."); return redirect("/login")
    return render_template("register")

# ---------------- chatbot ----------------
from services import chatbot_service

def status_tool(ref):
    c = q("SELECT * FROM complaints WHERE ref=?", ref.upper()).fetchone()
    if not c: return "invalid"
    u = me()
    if not u: return "anon"
    if u["role"] == "CITIZEN" and c["user_id"] != u["id"]: return "denied"
    
    canon = c["cluster_id"] or c["id"]
    head = q("SELECT * FROM complaints WHERE id=?", canon).fetchone()
    w = q("SELECT name FROM users WHERE id=?", head["worker_id"]).fetchone() if head["worker_id"] else None
    ms = members(canon)
    age = days(c["created"], c["completed"])
    sla_state = "met" if c["status"] == "COMPLETED" and age <= SLA_DAYS else "late" if c["status"] == "COMPLETED" else "overdue" if age > SLA_DAYS else "ok"
    
    return dict(
        ref=c["ref"], category=c["cat"], status=c["status"],
        submitted=c["created"][:10], crew=w["name"] if w else None,
        level=head["ovr_level"] or head["prio_level"] or "LOW",
        ai_level=head["prio_level"], manual=bool(head["ovr_level"]),
        expl=head["prio_expl"] or "No priority breakdown.",
        linked=bool(c["cluster_id"]), n=len(ms),
        sla=(sla_state, f"{abs(SLA_DAYS - age):.1f} days", SLA_DAYS)
    )

def metrics_tool():
    """Safe live aggregation metrics for Commissioner Municipal Intelligence Assistant."""
    total = q("SELECT COUNT(*) FROM complaints").fetchone()[0] or 0
    unique = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NULL").fetchone()[0] or 0
    dups = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NOT NULL").fetchone()[0] or 0
    open_n = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NULL AND status!='COMPLETED'").fetchone()[0] or 0
    done_n = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NULL AND status='COMPLETED'").fetchone()[0] or 0
    crit_n = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NULL AND status!='COMPLETED' AND (prio_level IN ('CRITICAL', 'HIGH') OR ovr_level IN ('CRITICAL', 'HIGH'))").fetchone()[0] or 0
    unassigned = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NULL AND status='SUBMITTED'").fetchone()[0] or 0
    top_wards = q("SELECT COALESCE(locality, loc, 'Unknown') as w, COUNT(*) as c FROM complaints GROUP BY w ORDER BY c DESC LIMIT 3").fetchall()
    top_cats = q("SELECT cat, COUNT(*) as c FROM complaints GROUP BY cat ORDER BY c DESC LIMIT 3").fetchall()
    done_rows = q("SELECT created, completed FROM complaints WHERE cluster_id IS NULL AND status='COMPLETED'").fetchall()
    sla_met = sum(1 for r in done_rows if days(r["created"], r["completed"]) <= SLA_DAYS)
    sla_pct = round(100 * sla_met / len(done_rows)) if done_rows else 100
    return {
        "total": total, "unique": unique, "dups": dups, "open": open_n, "done": done_n,
        "critical": crit_n, "unassigned": unassigned,
        "top_wards": [(r["w"], r["c"]) for r in top_wards],
        "top_cats": [(r["cat"], r["c"]) for r in top_cats],
        "sla_pct": sla_pct, "sla_days": SLA_DAYS
    }

@app.route("/api/chatbot", methods=["POST"])
def chatbot_api():
    data = request.get_json(silent=True) or {}
    msg = data.get("message", "")
    act = data.get("action")
    hint = data.get("lang") or session.get("lang") or "en"
    
    res, new_ctx = chatbot_service.respond(
        msg, session.get("cb_ctx"), me(), status_tool, hint=hint, action=act, metrics_tool=metrics_tool
    )
    session["cb_ctx"] = new_ctx
    return jsonify(res)

@app.route("/profile")
def profile():
    u = me()
    if not u: return redirect("/login")
    return render_template("profile", u=u)

@app.route("/change-password", methods=["GET", "POST"])
def change_password():
    u = me()
    if not u: return redirect("/login")
    if request.method == "POST":
        f = request.form
        cur_pw, new_pw, conf_pw = f.get("current", ""), f.get("password", ""), f.get("confirm", "")
        if not check_password_hash(u["pw"], cur_pw):
            flash("Current password is incorrect.")
        elif len(new_pw) < 8 or not re.search(r"\d", new_pw) or not re.search(r"[A-Za-z]", new_pw):
            flash("New password needs 8+ characters with letters and a digit.")
        elif new_pw != conf_pw:
            flash("New passwords do not match.")
        else:
            q("UPDATE users SET pw=? WHERE id=?", generate_password_hash(new_pw), u["id"])
            audit("CHANGE_PASSWORD", "user", u["id"])
            db().commit()
            flash("Password updated successfully.")
            return redirect("/profile")
    return render_template("change_password", u=u)

@app.route("/preferences", methods=["POST"])
def preferences():
    u = me()
    theme = request.form.get("theme")
    lang = request.form.get("lang")
    if theme in ("light", "dark"):
        session["theme"] = theme
    if lang in ("en", "te", "hi"):
        session["lang"] = lang
    if u:
        if theme in ("light", "dark"):
            q("UPDATE users SET theme=? WHERE id=?", theme, u["id"])
        if lang in ("en", "te", "hi"):
            q("UPDATE users SET lang=? WHERE id=?", lang, u["id"])
        db().commit()
        g.user = me()
    flash("Preferences saved." if session.get("lang") == "en" else "ప్రాధాన్యతలు భద్రపరచబడ్డాయి." if session.get("lang") == "te" else "प्राथमिकताएं सहेजी गईं।")
    nxt = request.referrer or "/profile"
    return redirect(nxt)

@app.route("/set-lang/<lang>")
def set_lang(lang):
    if lang in ("en", "te", "hi"):
        session["lang"] = lang
        u = me()
        if u:
            q("UPDATE users SET lang=? WHERE id=?", lang, u["id"])
            db().commit()
            g.user = me()
    nxt = request.referrer or "/"
    return redirect(nxt)

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        u = q("SELECT * FROM users WHERE email=?", email).fetchone()
        if u:
            notify(email, "Nagara Seva - Password Reset Request",
                   f"Hello {u['name']},\n\nA password reset request was received for your Nagara Seva account. Please contact your municipal administrator to issue a reset link or temporary credentials.\n")
        flash("If that email address is registered, instructions have been sent.")
        return redirect("/login")
    return render_template("forgot_password")


# ---------------- citizen ----------------
def fnum(name, lo, hi):
    v = request.form.get(name, "").strip()
    if not v: return None
    x = float(v)
    if not lo <= x <= hi: raise ValueError
    return x

@app.route("/citizen", methods=["GET", "POST"])
@need("CITIZEN")
def citizen():
    u = g.user
    if request.method == "POST":
        F = request.form; desc, loc, f = F.get("descr", "").strip(), F.get("loc", "").strip(), request.files.get("evidence"); err = None
        try: lat, lng, acc = fnum("lat", -90, 90), fnum("lng", -180, 180), fnum("acc", 0, 1e6)
        except ValueError: err = "Invalid map coordinates."; lat = lng = acc = None
        if (lat is None) != (lng is None): err = "Incomplete map coordinates."
        if not err and (not desc or len(desc) > 150): err = "Description is required (max 150 characters)."
        elif not err and (not loc or len(loc) > 150): err = "Location is required (max 150 characters)."
        elif not err and not F.get("declare"): err = "Please confirm the declaration."
        elif not err and (not f or not f.filename): err = "Attach one photo or video."
        if not err:
            ext = f.filename.rsplit(".", 1)[-1].lower(); data = f.read()
            if ext not in MAGIC or not MAGIC[ext](data): err = "Only real JPG, PNG, MP4 or MOV files are allowed."
        if not err and personal(desc): err = "This looks like a personal matter. Only municipal issues can be reported."
        if err: flash(err)
        else:
            name = uuid.uuid4().hex + "." + ext; Path(UP, name).write_bytes(data)
            d = dict(descr=desc, loc=loc, lat=lat, lng=lng, acc=acc, fmt=F.get("addr", "")[:300], locality=F.get("locality", "")[:100], city=F.get("city", "")[:100], postal=F.get("postal", "")[:12],
                     ucat=None, file=name, sha=hashlib.sha256(data).hexdigest(), pred=list(classify(desc)))
            ref, linked = create_complaint(u, d, d["pred"][0])
            flash(f"Complaint registered: {ref} - {d['pred'][0]}" + (" (linked to an existing report from the same area)" if linked else "")); return redirect("/citizen")
    rows = q("SELECT * FROM complaints WHERE user_id=? ORDER BY id DESC", u["id"]).fetchall()
    cnt = {s_: sum(r["status"] == s_ for r in rows) for s_ in ("SUBMITTED", "DISPATCHED", "IN_PROGRESS", "COMPLETED")}
    return render_template("citizen", page=request.args.get("p", "dash"), rows=rows, cnt=cnt, total=len(rows), u=u, cats=ALL_CATS)

@app.route("/citizen/c/<int:cid>")
@need("CITIZEN")
def citizen_detail(cid):
    c = q("SELECT * FROM complaints WHERE id=? AND user_id=?", cid, g.user["id"]).fetchone() or abort(404)
    canon = c["cluster_id"] or c["id"]
    st = q("SELECT status FROM complaints WHERE id=?", canon).fetchone()["status"]
    hist = q("SELECT action,at FROM history WHERE complaint_id IN (?,?) ORDER BY id", c["id"], canon).fetchall()
    return render_template("detail", c=c, st=st, hist=hist)

NAV = {"CITIZEN": [("Dashboard", "/citizen", "grid"), ("Submit Complaint", "/citizen?p=new", "plus"), ("My Complaints", "/citizen?p=list", "list"), ("Profile", "/citizen?p=profile", "user")],
       "ADMIN": [("Complaint Queue", "/staff", "list"), ("Duplicate Detection", "/staff/duplicates", "users")], "WORKER": [("My Tasks", "/staff", "list")], "COMMISSIONER": [("Overview", "/commissioner", "grid")]}
@app.context_processor
def shell():
    u = me(); nv = NAV.get(u["role"], []) if u else []
    initials = "".join(part[0].upper() for part in (u["name"] or "").split()[:2]) if (u and u["name"]) else "NS"
    theme = session.get("theme", "light")
    lang = session.get("lang", "en")
    role_titles = {
        "CITIZEN": "Civic Help Assistant",
        "ADMIN": "Complaint Analysis Assistant",
        "WORKER": "Field Work Assistant",
        "COMMISSIONER": "Municipal Intelligence Assistant"
    }
    assistant_title = role_titles.get(u["role"], "Civic Help Assistant") if u else "Civic Help Assistant"
    return dict(
        cu=u, nav=nv, initials=initials, theme=theme, lang=lang, assistant_title=assistant_title,
        site=dict(email=os.getenv("CONTACT_EMAIL", "support@nagaraseva.ap.gov.in"),
                  phone=os.getenv("CONTACT_PHONE", "1800-425-0001"),
                  office=os.getenv("CONTACT_OFFICE", "Municipal Corporation Office, Andhra Pradesh"),
                  geo_search=os.getenv("GEO_SEARCH_URL", "https://nominatim.openstreetmap.org/search"),
                  geo_rev=os.getenv("GEO_REVERSE_URL", "https://nominatim.openstreetmap.org/reverse"),
                  tiles=os.getenv("MAP_TILES_URL", "https://tile.openstreetmap.org/{z}/{x}/{y}.png"))
    )

@app.route("/media/<int:cid>")
def media(cid):
    u = me(); c = q("SELECT * FROM complaints WHERE id=?", cid).fetchone()
    if not u or not c or not (u["role"] == "ADMIN" or c["user_id"] == u["id"] or c["worker_id"] == u["id"]): abort(403)
    return send_from_directory(UP, c["file"])

# ---------------- staff ----------------
def issue_rows(worker=None):
    out = []
    for c in q("SELECT * FROM complaints WHERE cluster_id IS NULL").fetchall():
        if worker and c["worker_id"] != worker: continue
        m = members(c["id"])
        out.append(dict(c=c, n=len(m), score=c["prio_score"] or 0, age=days(c["created"], c["completed"]), links=[x["ref"] for x in m[1:]],
                        flags=[x["flag"] for x in m if x["flag"]], overdue=c["status"] != "COMPLETED" and days(c["created"]) > SLA_DAYS))
    return sorted(out, key=lambda r: (r["c"]["status"] == "COMPLETED", -r["score"]))

@app.route("/staff")
@need("ADMIN", "WORKER")
def staff():
    u = g.user
    workers = q("SELECT id,name FROM users WHERE role='WORKER'").fetchall()
    return render_template("staff", rows=issue_rows(u["id"] if u["role"] == "WORKER" else None), workers=workers, u=u, cats=ALL_CATS)

def transition(cid, allowed_from, new, field, email_subject, email_body):
    u = me(); c = q("SELECT * FROM complaints WHERE id=? AND cluster_id IS NULL", cid).fetchone()
    if not u or u["role"] not in ("ADMIN", "WORKER") or not c: abort(404)
    if u["role"] == "WORKER" and c["worker_id"] != u["id"]: abort(403)
    if c["status"] not in allowed_from: flash(f"Invalid transition from {c['status']}."); return
    q(f"UPDATE complaints SET status=?, {field}=? WHERE id=? OR cluster_id=?", new, now(), cid, cid); log(cid, new)
    for m in members(cid):
        cu = q("SELECT * FROM users WHERE id=?", m["user_id"]).fetchone()
        notify(cu["email"], email_subject.format(ref=m["ref"]), email_body.format(name=cu["name"], ref=m["ref"], loc=m["loc"], notes=""))
    db().commit(); flash(f"{new.replace('_', ' ').title()} - citizens notified (see outbox status).")

@app.route("/staff/<int:cid>/dispatch", methods=["POST"])
@need("ADMIN")
def dispatch(cid):
    w = q("SELECT id FROM users WHERE id=? AND role='WORKER'", request.form.get("worker_id")).fetchone()
    if not w: flash("Choose a worker (create one with the create-staff command)."); return redirect("/staff")
    q("UPDATE complaints SET worker_id=? WHERE id=?", w["id"], cid)
    transition(cid, ("SUBMITTED", "UNDER_REVIEW"), "DISPATCHED", "dispatched", "Nagara Seva - Municipal Work Dispatched: {ref}",
               "Hello {name},\n\nYour complaint {ref} at {loc} has been assigned and a municipal crew has been dispatched.\n")
    return redirect("/staff")
@app.route("/staff/<int:cid>/start", methods=["POST"])
@need("ADMIN", "WORKER")
def start(cid):
    transition(cid, ("DISPATCHED",), "IN_PROGRESS", "started", "Nagara Seva - Work Started: {ref}",
               "Hello {name},\n\nWork on your complaint {ref} at {loc} has started and is currently in progress.\n"); return redirect("/staff")
@app.route("/staff/<int:cid>/complete", methods=["POST"])
@need("ADMIN", "WORKER")
def complete(cid):
    transition(cid, ("IN_PROGRESS",), "COMPLETED", "completed", "Nagara Seva - Work Completed: {ref}",
               "Hello {name},\n\nThe municipal team has marked the work on complaint {ref} at {loc} as completed.\n"); return redirect("/staff")
@app.route("/staff/<int:cid>/cluster")
@need("ADMIN")
def cluster(cid):
    c = q("SELECT * FROM complaints WHERE id=? AND cluster_id IS NULL", cid).fetchone() or abort(404)
    return render_template("cluster", c=c, ms=members(cid))

@app.route("/staff/split/<int:mid>", methods=["POST"])
@need("ADMIN")
def split(mid):
    m = q("SELECT * FROM complaints WHERE id=?", mid).fetchone()
    if not m: flash("Complaint not found. No changes made."); return redirect("/staff")
    if m["cluster_id"] is None: flash("That complaint is not a linked report (the primary report cannot be split). No changes made."); return redirect("/staff")
    old = m["cluster_id"]
    try:
        q("UPDATE complaints SET cluster_id=NULL,status='SUBMITTED',worker_id=NULL,dispatched=NULL,started=NULL,completed=NULL WHERE id=?", mid)
        log(mid, "Split from cluster"); audit("SPLIT", "complaint", mid, f"from cluster {old}"); recalc(mid, "split"); recalc(old, "split"); db().commit()
    except Exception:
        db().rollback(); app.logger.exception("split failed"); flash("Split failed. No changes were made."); return redirect(f"/staff/{old}/cluster")
    flash(f"{m['ref']} is now an independent issue."); return redirect(f"/staff/{old}/cluster" if len(members(old)) > 1 else "/staff")

@app.route("/staff/<int:cid>/category", methods=["POST"])
@need("ADMIN")
def confirm_category(cid):
    cat = request.form.get("category")
    if cat not in ALL_CATS or not q("SELECT 1 FROM complaints WHERE id=?", cid).fetchone(): flash("Invalid category or complaint. No changes made."); return redirect("/staff")
    q("UPDATE complaints SET confirmed_cat=?, cat=? WHERE id=?", cat, cat, cid)
    audit("CONFIRM_CATEGORY", "complaint", cid, cat); recalc(cid, "category confirmed"); db().commit(); flash("Category confirmed. The AI prediction is kept for audit."); return redirect("/staff")

@app.route("/staff/<int:cid>/reanalyze", methods=["POST"])
@need("ADMIN")
def reanalyze(cid):
    recalc(cid, "manual re-run"); audit("REANALYZE", "complaint", cid); db().commit(); flash("Analysis re-run; the previous result is kept in the analysis history."); return redirect("/staff")

@app.route("/api/priority_detail/<int:cid>")
@need("ADMIN", "COMMISSIONER")
def priority_detail(cid):
    """Return structured priority breakdown for the 'Why?' modal."""
    c = q("SELECT * FROM complaints WHERE id=? AND cluster_id IS NULL", cid).fetchone() or abort(404)
    ms = members(cid)
    factors = json.loads(c["prio_factors"]) if c["prio_factors"] else {}
    n_users = len({m["user_id"] for m in ms})
    age = days(c["created"], c["completed"])
    sla_days = sla_for(c["cat"])
    # Build human-readable breakdown
    sev_map = {"LOW": (4, "Minor / cosmetic issue"), "MEDIUM": (12, "Notable issue affecting some residents"),
               "HIGH": (22, "Significant issue causing disruption"), "CRITICAL": (30, "Safety emergency or structural hazard")}
    sev = c["sev"] or "MEDIUM"
    sev_pts, sev_desc = sev_map.get(sev, (12, ""))
    safety_pts = factors.get("safety", 0)
    safety_desc = ("Sparking/live wire, structural collapse, open manhole or contamination risk detected" if safety_pts == 25
                   else "Proximity to school, hospital, main road or public gathering detected" if safety_pts == 16
                   else "No critical safety keywords detected")
    impact_pts = factors.get("impact", 0)
    freq_pts = factors.get("frequency", 0)
    time_pts = factors.get("time", 0)
    score = c["prio_score"] or 0
    lvl = c["ovr_level"] or c["prio_level"] or "LOW"
    ai_lvl = c["prio_level"] or "LOW"
    overridden = bool(c["ovr_level"])
    # Category SLA label
    cat_sla = {7: "Standard (7 days)", 3: "Urgent (3 days)", 1: "Emergency (1 day)", 14: "Non-critical (14 days)"}.get(int(sla_days), f"{int(sla_days)} days")
    return jsonify({
        "ref": c["ref"], "cat": c["cat"], "sev": sev,
        "breakdown": [
            {"label": "Base Category Severity", "pts": sev_pts, "max": 30, "desc": f"{sev} — {sev_desc}"},
            {"label": "Safety / Urgency Factors", "pts": safety_pts, "max": 25, "desc": safety_desc},
            {"label": "Impact & Scale", "pts": impact_pts, "max": 20, "desc": f"{n_users} linked report(s); area/duration signals"},
            {"label": "Citizen Consensus (Duplicates)", "pts": freq_pts, "max": 15, "desc": f"{n_users} distinct citizen(s) reported this issue"},
            {"label": "Escalation / SLA Urgency", "pts": time_pts, "max": 10, "desc": f"{age:.1f} days pending of {sla_days:g}-day SLA ({cat_sla})"},
        ],
        "score": score, "ai_level": ai_lvl, "final_level": lvl,
        "overridden": overridden,
        "ovr_reason": c["ovr_reason"],
        "expl": c["prio_expl"] or "",
        "n_reports": len(ms)
    })

@app.route("/staff/<int:cid>/override_priority", methods=["POST"])
@need("ADMIN", "COMMISSIONER")
def override_priority(cid):
    """Allow admin/commissioner to manually override the AI priority level."""
    c = q("SELECT * FROM complaints WHERE id=? AND cluster_id IS NULL", cid).fetchone()
    if not c: flash("Complaint not found."); return redirect("/staff")
    new_lvl = request.form.get("new_level", "").upper()
    reason = request.form.get("reason", "").strip()
    if new_lvl not in ("LOW", "MEDIUM", "HIGH", "CRITICAL"):
        flash("Invalid priority level."); return redirect("/staff")
    if not reason or len(reason) < 10:
        flash("A reason of at least 10 characters is required for a manual override."); return redirect("/staff")
    old_lvl = c["ovr_level"] or c["prio_level"] or "LOW"
    u = g.user
    q("UPDATE complaints SET ovr_level=?, ovr_reason=?, ovr_by=?, ovr_at=? WHERE id=? OR cluster_id=?",
      new_lvl, reason[:500], u["id"], now(), cid, cid)
    q("INSERT INTO priority_overrides(complaint_id,actor,old_level,new_level,reason,ai_baseline_score,ai_baseline_level,at) VALUES(?,?,?,?,?,?,?,?)",
      cid, u["id"], old_lvl, new_lvl, reason[:500], c["prio_score"], c["prio_level"], now())
    log(cid, f"Priority overridden: {old_lvl} → {new_lvl}")
    audit("OVERRIDE_PRIORITY", "complaint", cid, f"new={new_lvl} reason={reason[:80]}")
    db().commit()
    flash(f"Priority overridden to {new_lvl}. Original AI analysis preserved.")
    return redirect("/staff")

@app.route("/staff/duplicates")
@need("ADMIN")
def duplicates():
    rows = q("""SELECT s.*, a.ref aref, a.descr adesc, a.cat acat, a.loc aloc, b.ref bref, b.descr bdesc, b.cat bcat, b.loc bloc FROM dup_sugg s
                JOIN complaints a ON a.id=s.new_id JOIN complaints b ON b.id=s.cand_id WHERE s.status='PENDING' ORDER BY s.conf DESC""").fetchall()
    return render_template("dups", rows=[dict(r, d=json.loads(r["detail"])) for r in rows], high=DUP_HIGH)

@app.route("/staff/dup/<int:sid>/<act>", methods=["POST"])
@need("ADMIN")
def dup_action(sid, act):
    s_ = q("SELECT * FROM dup_sugg WHERE id=? AND status='PENDING'", sid).fetchone()
    if not s_ or act not in ("confirm", "reject"): flash("Suggestion not found."); return redirect("/staff/duplicates")
    if act == "reject": q("UPDATE dup_sugg SET status='REJECTED' WHERE id=?", sid); audit("DUP_REJECT", "dup_sugg", sid)
    else:
        n, c = (q("SELECT * FROM complaints WHERE id=?", s_[k]).fetchone() for k in ("new_id", "cand_id"))
        if n["cluster_id"] is not None or c["cluster_id"] is not None or members(n["id"]).__len__() > 1: flash("One of these reports is already linked elsewhere."); return redirect("/staff/duplicates")
        q("UPDATE complaints SET cluster_id=?,status=?,worker_id=? WHERE id=?", c["id"], c["status"], c["worker_id"], n["id"])
        q("UPDATE dup_sugg SET status='CONFIRMED' WHERE id=?", sid); log(n["id"], "Linked as duplicate"); audit("DUP_CONFIRM", "complaint", n["id"], f"into {c['id']}"); recalc(c["id"], "duplicate linked")
    db().commit(); flash("Duplicate suggestion " + act + "ed."); return redirect("/staff/duplicates")

@app.route("/staff/<int:cid>/evidence")
@need("ADMIN", "WORKER")
def evidence_check(cid):
    c = q("SELECT * FROM complaints WHERE id=?", cid).fetchone() or abort(404)
    u = g.user
    if u["role"] == "WORKER" and c["worker_id"] != u["id"]: abort(403)
    
    ms = members(c["cluster_id"] or c["id"])
    items = []
    for m in ms:
        p = os.path.join(UP, m["file"])
        exists = os.path.exists(p)
        actual_sha = hashlib.sha256(Path(p).read_bytes()).hexdigest() if exists else None
        
        status = "VERIFIED" if exists and actual_sha == m["sha"] else "MODIFIED" if exists else "MISSING"
        dups = q("SELECT id, ref FROM complaints WHERE sha=? AND id!=?", m["sha"], m["id"]).fetchall() if m["sha"] else []
        
        visual_detections = []
        try:
            from services import image_service
            if exists and m["file"].lower().rsplit(".", 1)[-1] in ("jpg", "jpeg", "png"):
                visual_detections = image_service.detect_civic_issues(p)
        except Exception:
            pass
        
        items.append(dict(m=m, status=status, actual_sha=actual_sha, dups=dups, visual=visual_detections))
        
    return render_template("evidence", c=c, items=items, u=u)

# ---------------- commissioner ----------------
@app.route("/commissioner")
@need("COMMISSIONER")
def commissioner():
    rows = issue_rows()
    
    # Safely convert sqlite3.Row to dict for dictionary methods (.get)
    open_ = [r for r in rows if dict(r["c"]).get("status") != "COMPLETED"]
    done = [r for r in rows if dict(r["c"]).get("status") == "COMPLETED"]
    
    # SLA Metrics
    sla_met = sum(1 for r in done if r.get("age", 0) <= SLA_DAYS)
    sla_pct = round(100 * sla_met / len(done)) if done else None
    
    # Locality / Ward Breakdown
    wards = {}
    for r in rows:
        c = dict(r["c"])
        w = c.get("locality") or c.get("loc") or c.get("city") or "Unspecified"
        wards[w] = wards.get(w, 0) + 1
        
    # Category & Priority Breakdown
    cats = {}
    prios = {"LOW": 0, "MEDIUM": 0, "HIGH": 0, "CRITICAL": 0}
    for r in rows:
        c = dict(r["c"])
        cat_name = c.get("cat") or "Other Municipal Issue"
        cats[cat_name] = cats.get(cat_name, 0) + 1
        
        lvl = c.get("ovr_level") or c.get("prio_level") or "LOW"
        prios[lvl] = prios.get(lvl, 0) + 1

    load_rows = q("""
        SELECT u.id, u.name, 
               COALESCE(SUM(c.status!='COMPLETED'), 0) AS open_n, 
               COALESCE(SUM(c.status='COMPLETED'), 0) AS done_n 
        FROM users u
        LEFT JOIN complaints c ON c.worker_id=u.id AND c.cluster_id IS NULL 
        WHERE u.role='WORKER'
        GROUP BY u.id, u.name
    """).fetchall()

    worker_names = [w["name"] for w in load_rows]
    worker_open = [w["open_n"] for w in load_rows]
    worker_done = [w["done_n"] for w in load_rows]

    total_dups = q("SELECT COUNT(*) FROM complaints WHERE cluster_id IS NOT NULL").fetchone()[0]

    chart_data = {
        "ward": {"labels": list(wards.keys()), "cols": [{"name": "Issues", "values": list(wards.values())}]},
        "cat": {"labels": list(cats.keys()), "cols": [{"name": "Issues", "values": list(cats.values())}]},
        "prio": {"labels": list(prios.keys()), "cols": [{"name": "Issues", "values": list(prios.values())}]},
        "sla": {"labels": ["Met Target", "Exceeded Target"], "cols": [{"name": "Issues", "values": [sla_met, max(0, len(done) - sla_met)]}]},
        "rp": {"labels": ["Open Pending", "Completed"], "cols": [{"name": "Issues", "values": [len(open_), len(done)]}]},
        "month": {"labels": ["Current"], "cols": [{"name": "Received", "values": [len(rows)]}, {"name": "Resolved", "values": [len(done)]}]},
        "worker": {"labels": worker_names, "cols": [{"name": "Open", "values": worker_open}, {"name": "Completed", "values": worker_done}]},
        "dup": {"labels": ["Unique Issues", "Linked Duplicates"], "cols": [{"name": "Count", "values": [len(rows), total_dups]}]}
    }
    
    stats = dict(
        reports=q("SELECT COUNT(*) FROM complaints").fetchone()[0],
        unique=len(rows),
        dups=total_dups,
        pending=sum(dict(r["c"]).get("status") == "SUBMITTED" for r in rows),
        dispatched=sum(dict(r["c"]).get("status") == "DISPATCHED" for r in rows),
        progress=sum(dict(r["c"]).get("status") == "IN_PROGRESS" for r in rows),
        done=len(done),
        overdue=sum(r.get("overdue", False) for r in open_),
        crit=sum(dict(r["c"]).get("prio_level") in ("CRITICAL", "HIGH") for r in open_),
        avg=round(sum(r.get("age", 0) for r in done) / len(done), 1) if done else None,
        sla_pct=sla_pct
    )
    
    cluster_counts = [r.get("n", 1) for r in rows]
    dup_stats = dict(
        clusters=len([n for n in cluster_counts if n > 1]),
        largest=max(cluster_counts + [1])
    )
    
    return render_template(
        "commissioner",
        s=stats,
        open_=open_,
        load=load_rows,
        sla=SLA_DAYS,
        ts=now(),
        data=chart_data,
        dup=dup_stats,
        cats=cats,
        prios=prios,
        wards=wards
    )
# ---------------- CLI ----------------
@app.cli.command("create-staff")
@click.option("--email", prompt=True)
@click.option("--name", prompt=True)
@click.option("--role", type=click.Choice(["ADMIN", "WORKER", "COMMISSIONER"]), prompt=True)
@click.password_option()
def create_staff(email, name, role, password):
    init(); con = sqlite3.connect(DB)
    con.execute("INSERT INTO users(name,email,pw,role,created) VALUES(?,?,?,?,?)", (name, email.lower(), generate_password_hash(password), role, now())); con.commit()
    click.echo(f"Created {role} {email}")

NEWCOLS = {"user_cat": "TEXT", "pred_cat": "TEXT", "cat_conf": "REAL", "sentiment": "TEXT", "sent_score": "REAL", "sent_expl": "TEXT", "prio_score": "INT", "prio_level": "TEXT", "prio_factors": "TEXT",
           "prio_expl": "TEXT", "analysis_status": "TEXT", "analysis_at": "TEXT", "fmt_addr": "TEXT", "locality": "TEXT", "city": "TEXT", "postal": "TEXT", "gps_acc": "REAL", "confirmed_cat": "TEXT",
           "ovr_level": "TEXT", "ovr_reason": "TEXT", "ovr_by": "INT", "ovr_at": "TEXT"}
def init():
    existed = os.path.exists(DB) and os.path.getsize(DB) > 0
    con = sqlite3.connect(DB); had = {r[1] for r in con.execute("PRAGMA table_info(complaints)")}
    if existed and had and set(NEWCOLS) - had:
        shutil.copy2(DB, f"{DB}.bak-{datetime.now():%Y%m%d%H%M%S}")
    con.executescript(SCHEMA)
    have = {r[1] for r in con.execute("PRAGMA table_info(complaints)")}
    for c in NEWCOLS:
        if c not in have: con.execute(f"ALTER TABLE complaints ADD COLUMN {c} {NEWCOLS[c]}")
    con.execute("CREATE INDEX IF NOT EXISTS ix_c_status ON complaints(status)"); con.execute("CREATE INDEX IF NOT EXISTS ix_c_cluster ON complaints(cluster_id)")
    # priority_overrides table (new feature G)
    con.execute("CREATE TABLE IF NOT EXISTS priority_overrides(id INTEGER PRIMARY KEY, complaint_id INT, actor INT, old_level TEXT, new_level TEXT, reason TEXT, ai_baseline_score INT, ai_baseline_level TEXT, at TEXT)")
    # users preferences columns
    have_u = {r[1] for r in con.execute("PRAGMA table_info(users)")}
    for col, typ in [("lang", "TEXT DEFAULT 'en'"), ("theme", "TEXT DEFAULT 'light'")]:
        if col not in have_u:
            con.execute(f"ALTER TABLE users ADD COLUMN {col} {typ}")
    con.commit(); con.close()
    with app.app_context():
        for r in q("SELECT id,descr,cat FROM complaints WHERE pred_cat IS NULL").fetchall():
            p, sn = classify(r["descr"]), sentiment(r["descr"])
            q("UPDATE complaints SET user_cat=cat,pred_cat=?,cat_conf=?,sentiment=?,sent_score=?,sent_expl=? WHERE id=?", p[0], p[1], sn["label"], sn["score"], sn["expl"], r["id"])
        for r in q("SELECT id FROM complaints WHERE cluster_id IS NULL AND prio_score IS NULL").fetchall(): recalc(r["id"])
        db().commit()

init()

# ---------------- templates ----------------
from ui import T, P, tr
app.jinja_env.globals["P"] = P
app.jinja_env.globals["tr"] = tr
app.jinja_loader = DictLoader(T)

if __name__ == "__main__":
    app.run(debug=os.getenv("FLASK_DEBUG") == "1")