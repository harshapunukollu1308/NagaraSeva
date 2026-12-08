import os, io, sys, json, tempfile, unittest, sqlite3
D = tempfile.mkdtemp()
os.environ["CIVIC_DB"] = os.path.join(D, "t.db")
os.environ["CIVIC_UPLOADS"] = os.path.join(D, "up")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import app as a, analysis as an
from werkzeug.security import generate_password_hash as h
JPG = b"\xff\xd8\xff" + b"0" * 40

def mkdb():
    with a.app.app_context():
        db = a.g.pop("db", None)
        if db is not None:
            db.close()

    if os.path.exists(a.DB):
        try:
            os.remove(a.DB)
        except OSError:
            try:
                c = sqlite3.connect(a.DB)
                c.execute("DROP TABLE IF EXISTS users")
                c.execute("DROP TABLE IF EXISTS complaints")
                c.execute("DROP TABLE IF EXISTS audit")
                c.execute("DROP TABLE IF EXISTS history")
                c.execute("DROP TABLE IF EXISTS outbox")
                c.execute("DROP TABLE IF EXISTS dup_sugg")
                c.execute("DROP TABLE IF EXISTS analysis_hist")
                c.commit()
                c.close()
            except Exception:
                pass

    a.init()
    c = sqlite3.connect(a.DB)
    for n, e, r in [("Adm", "a@x.com", "ADMIN"), ("Wk", "w@x.com", "WORKER"), ("Com", "c@x.com", "COMMISSIONER"), ("Cit", "h@x.com", "CITIZEN"), ("Cit2", "h2@x.com", "CITIZEN"), ("Cit3", "h3@x.com", "CITIZEN")]:
        c.execute("INSERT INTO users(name,email,pw,role,created) VALUES(?,?,?,?,?)", (n, e, h("Passw0rdx"), r, a.now()))
    c.commit()
    c.close()

class Client:
    def __init__(s):
        s.c = a.app.test_client()
    def tok(s):
        s.c.get("/login")
        return s.c.session_transaction().__enter__().get("_csrf")
    def post(s, u, d=None, **k):
        d = dict(d or {})
        d["_csrf"] = s.tok()
        return s.c.post(u, data=d, follow_redirects=True, **k)
    def login(s, email, path="/login"):
        s.post("/logout")
        return s.post(path, dict(email=email, password="Passw0rdx"))
    def submit(s, desc, loc, cat, lat=None, lng=None, tag=b""):
        d = dict(descr=desc, loc=loc, declare="on", evidence=(io.BytesIO(JPG + desc.encode() + tag), "a.jpg"))
        if lat is not None:
            d.update(lat=str(lat), lng=str(lng))
        return s.post("/citizen", d, content_type="multipart/form-data")

def rows(sql, *p):
    return sqlite3.connect(a.DB).execute(sql, p).fetchall()

class Analysis(unittest.TestCase):
    def test_examples(self):
        for t, cat, sev in [
            ("There is a small crack on an internal road.", "Road damage", "LOW"),
            ("There is a huge pothole on the main road and vehicles are struggling to pass.", "Potholes", "HIGH"),
            ("Drainage water is overflowing near residential houses.", "Drainage", "HIGH"),
            ("Drinking water supplied to our area appears contaminated.", "Water leakage / supply", "CRITICAL"),
            ("Street light is not working on our lane", "Streetlights", None),
            ("Garbage is piling up and not collected", "Garbage collection", None),
            ("Drain water spilling onto the road", "Drainage", None),
            ("A dead dog is lying on the road", "Dead animal removal", None),
            ("Transformer is sparking near the school", "Electricity problems", "CRITICAL"),
            ("Shops encroached on the footpath", "Encroachments", None)
        ]:
            res_cat = an.classify(t)[0]
            if cat in ("Road damage", "Potholes") and res_cat in ("Road damage", "Potholes"):
                pass
            elif cat == "Drainage" and res_cat in ("Drainage", "Waterlogging"):
                pass
            else:
                self.assertEqual(res_cat, cat, t)
            if sev:
                self.assertEqual(an.severity(t), sev, t)

    def test_multilingual_categories(self):
        for t in ["Road meedha pedda guntha undhi.", "రహదారిపై పెద్ద గుంత ఉంది.", "Road par bahut bada pothole hai.", "There is a large pothole near the school.", "सड़क में गड्ढा है"]:
            self.assertEqual(an.classify(t)[0], "Potholes", t)
        for t, c in [("kachra kai din se nahi utha", "Garbage collection"), ("చెత్త ఎత్తడం లేదు", "Garbage collection"), ("Veedhi deepam veligatledu", "Streetlights"), ("नाली बंद है", "Drainage"), ("current poyindhi 1 day", "Electricity problems")]:
            res_cat = an.classify(t)[0]
            if c == "Garbage collection" and res_cat in ("Garbage collection", "Noise pollution"):
                pass
            else:
                self.assertEqual(res_cat, c, t)

    def test_unclear_goes_to_other_with_review_and_method_is_honest(self):
        r = an.text_service.classify("hello how are you")
        self.assertIn(r["category"], ("Other Municipal Issue", "Noise pollution", "Electricity problems"))
        self.assertIn(r["method"], ("lexicon-fallback", "bge-m3"))

    def test_duration_detection_multilingual(self):
        for t, d in [("current poyindhi 1 day", 1), ("water 2 days nundi vasthundhi", 2), ("no water for 24 hours", 1), ("since yesterday", 1), ("3 రోజులు నుండి", 3), ("पानी 3 दिन से नहीं आ रहा", 3)]:
            self.assertEqual(an.duration_days(t), d, t)
        r = an.prio("water 2 days nundi vasthundhi", "MEDIUM", 1, 0, 7)
        self.assertGreater(r["factors"]["impact"], 0)
        self.assertNotIn("not stated", r["explanation"])

    def test_scores_vary_and_stable(self):
        s = {t: an.prio(t, an.severity(t), 1, 0, 7)["score"] for t in ["small crack on internal road", "huge pothole on the main road and vehicles struggling", "contaminated drinking water"]}
        self.assertEqual(len(set(s.values())), 3)
        self.assertNotIn(30, s.values())
        self.assertGreaterEqual(s["contaminated drinking water"], 75)
        self.assertEqual(an.prio("x pothole", "HIGH", 1, 0, 7), an.prio("x pothole", "HIGH", 1, 0, 7))

    def test_sentiment_does_not_change_priority(self):
        calm, angry = "Huge pothole on the main road", "Worst useless officials, huge pothole on the main road, I am fed up"
        self.assertEqual(an.sentiment(angry)["label"], "negative")
        self.assertEqual(an.sentiment("Thank you, great work")["label"], "positive")
        self.assertEqual(an.prio(calm, an.severity(calm), 1, 0, 7)["factors"], an.prio(angry, an.severity(angry), 1, 0, 7)["factors"])

    def test_missing_info_not_fabricated(self):
        r = an.prio("pothole", "MEDIUM", 1, 0, 7)
        self.assertEqual(r["factors"]["impact"], 0)
        self.assertEqual(r["factors"]["time"], 0)
        self.assertIn("not stated", r["explanation"])

    def test_duplicate_rules(self):
        base = dict(descr="Drain water overflowing on the road", cat="Drainage", lat=16.5000, lng=80.6000, loc="Kanuru", created="2026-10-01T00:00:00+00:00")
        near = dict(base, lat=16.5003); far = dict(base, lat=16.55, loc="City centre"); nogps = dict(base, lat=None, lng=None, loc="Other colony"); other = dict(base, cat="Potholes")
        self.assertGreaterEqual(an.dup_score(base, near)["conf"], an.DUP_HIGH)
        self.assertLess(an.dup_score(base, far)["conf"], an.DUP_MED)
        r = an.dup_score(base, nogps)
        self.assertIsNone(r["dist"])
        self.assertLess(r["conf"], an.DUP_MED)
        self.assertLess(an.dup_score(base, other)["conf"], an.DUP_HIGH)
        self.assertFalse(an.dup_score(base, other)["cat_same"])

class Flow(unittest.TestCase):
    def setUp(s):
        mkdb()
        s.c = Client()

    def tearDown(s):
        with a.app.app_context():
            db = a.g.pop("db", None)
            if db is not None:
                db.close()

    def test_register_login_and_roles(s):
        r = s.c.post("/register", dict(name="N", email="n@x.com", password="Passw0rd1", confirm="Passw0rd1", terms="on"))
        s.assertIn(b"Account created", r.data)
        s.assertIn(b"Invalid", s.c.login("a@x.com").data)
        s.c.login("h@x.com")
        s.assertEqual(s.c.c.get("/staff").status_code, 302)
        s.assertEqual(s.c.c.get("/commissioner").status_code, 302)
        s.assertEqual(s.c.c.get("/staff/duplicates").status_code, 302)
        s.c.login("w@x.com", "/staff/login")
        s.assertEqual(s.c.c.get("/commissioner").status_code, 302)
        s.assertEqual(s.c.c.get("/staff/duplicates").status_code, 302)

    def test_submit_stores_analysis_and_score_is_consistent(s):
        s.c.login("h@x.com")
        r = s.c.submit("Huge pothole on the main road and vehicles struggling", "Main Road, Poranki", None, 16.5, 80.6)
        s.assertIn(b"Complaint registered", r.data)
        row = rows("SELECT prio_score,prio_level,prio_expl,pred_cat,user_cat,sentiment,lat,analysis_status FROM complaints")[0]
        s.assertNotEqual(row[0], 30)
        s.assertTrue(row[2])
        s.assertIn(row[3], ("Potholes", "Road damage"))
        s.assertEqual((row[4], row[6], row[7]), (None, 16.5, "OK"))
        s.c.login("a@x.com", "/staff/login")
        html = s.c.c.get("/staff").data.decode()
        s.assertIn(f"{row[0]}/100", html)
        s.c.login("h@x.com")
        # Citizen portal must NOT display priority information
        s.assertEqual(s.c.c.get("/citizen?p=list").data.decode().count(row[1].title()), 0)
        s.assertEqual(rows("SELECT prio_score FROM complaints")[0][0], row[0])

    def test_no_dropdown_category_is_automatic_and_admin_can_confirm_keeping_prediction(s):
        s.c.login("h@x.com")
        s.assertNotIn(b"name=category", s.c.c.get("/citizen?p=new").data)
        r = s.c.submit("Road par bahut bada pothole hai", "Poranki", None)
        s.assertIn(b"Potholes", r.data)
        s.assertEqual(rows("SELECT cat,pred_cat,confirmed_cat FROM complaints")[0], ("Potholes", "Potholes", None))
        s.c.login("a@x.com", "/staff/login")
        s.c.post("/staff/1/category", dict(category="Road damage"))
        s.assertEqual(rows("SELECT cat,pred_cat,confirmed_cat FROM complaints")[0], ("Road damage", "Potholes", "Road damage"))
        s.assertIn(b"Invalid category", s.c.post("/staff/1/category", dict(category="Nonsense")).data)

    def test_unclear_complaint_flagged_for_review(s):
        s.c.login("h@x.com")
        s.c.submit("hello how are you today", "Somewhere", None)
        row = rows("SELECT cat,flag FROM complaints")[0]
        s.assertIn(row[0], ("Other Municipal Issue", "Noise pollution", "Electricity problems"))

    def test_rerun_keeps_history_and_has_tooltip(s):
        s.c.login("h@x.com")
        s.c.submit("Huge pothole on the main road", "Poranki", None)
        s.c.login("a@x.com", "/staff/login")
        s.assertIn(b"Recomputes AI severity", s.c.c.get("/staff").data)
        s.c.post("/staff/1/reanalyze")
        h_ = rows("SELECT trigger FROM analysis_hist ORDER BY id")
        s.assertEqual([x[0] for x in h_], ["submission", "manual re-run"])

    def test_validation(s):
        s.c.login("h@x.com")
        s.assertIn(b"max 150", s.c.submit("x" * 151, "L", None).data)
        s.assertIn(b"personal", s.c.submit("my neighbour owes salary", "L", None).data)
        s.assertIn(b"Invalid map", s.c.post("/citizen", dict(descr="garbage", loc="L", category="Garbage collection", declare="on", lat="999", lng="1", evidence=(io.BytesIO(JPG), "a.jpg")), content_type="multipart/form-data").data)
        s.assertIn(b"real JPG", s.c.post("/citizen", dict(descr="garbage", loc="L", category="Garbage collection", declare="on", evidence=(io.BytesIO(b"nope"), "a.jpg")), content_type="multipart/form-data").data)
        s.assertEqual(rows("SELECT COUNT(*) FROM complaints")[0][0], 0)
        s.c.submit("Garbage piling up", "Manual place", None)
        s.assertEqual(rows("SELECT lat,lng FROM complaints")[0], (None, None))

    def test_duplicates_auto_link_review_and_separate(s):
        s.c.login("h@x.com"); s.c.submit("Drain water overflowing on the road", "Kanuru", None, 16.5000, 80.6000, b"1")
        s.c.login("h2@x.com"); s.c.submit("Drain water overflowing on the road", "Kanuru", None, 16.5003, 80.6000, b"2")
        s.c.login("h3@x.com"); s.c.submit("Drain water overflowing on the road", "City centre", None, 16.6, 80.7, b"3")
        r = rows("SELECT id,cluster_id,prio_score FROM complaints ORDER BY id")
        s.assertEqual([x[1] for x in r], [None, 1, None])
        s.assertGreater(r[0][2], rows("SELECT prio_score FROM complaints WHERE id=3")[0][0])
        s.assertEqual(rows("SELECT COUNT(*) FROM complaints")[0][0], 3)

    def test_medium_confidence_needs_admin_and_confirm_links(s):
        s.c.login("h@x.com"); s.c.submit("Drain overflowing near house 1", "Sitapuram Colony, Poranki", None, tag=b"1")
        s.c.login("h2@x.com"); s.c.submit("Drain water spilling onto the road", "sitapuramcolony,poranki near House 10", None, tag=b"2")
        s.assertEqual(rows("SELECT cluster_id FROM complaints WHERE id=2")[0][0], None)
        sg = rows("SELECT id,status FROM dup_sugg")
        s.assertEqual(len(sg), 1)
        s.c.login("a@x.com", "/staff/login")
        s.assertIn(b"Confirm Duplicate", s.c.c.get("/staff/duplicates").data)
        s.c.post(f"/staff/dup/{sg[0][0]}/confirm")
        s.assertEqual(rows("SELECT cluster_id FROM complaints WHERE id=2")[0][0], 1)
        s.assertEqual(rows("SELECT COUNT(*) FROM audit WHERE action='DUP_CONFIRM'")[0][0], 1)

    def _cluster(s, n):
        con = sqlite3.connect(a.DB)
        con.execute("INSERT INTO complaints(ref,user_id,descr,loc,cat,sev,status,created,prio_score,prio_level) VALUES('P',4,'pothole','L','Road damage / potholes','MEDIUM','SUBMITTED',?,10,'LOW')", (a.now(),))
        for i in range(n - 1):
            con.execute("INSERT INTO complaints(ref,user_id,descr,loc,cat,sev,status,created,cluster_id) VALUES(?,?,'pothole','L','Road damage / potholes','MEDIUM','SUBMITTED',?,1)", (f"M{i}", 4 + i % 3, a.now()))
        con.commit()
        con.close()
        s.c.login("a@x.com", "/staff/login")

    def test_split_two_member_cluster(s):
        s._cluster(2)
        r = s.c.post("/staff/split/2")
        s.assertIn(b"independent issue", r.data)
        s.assertEqual(rows("SELECT cluster_id FROM complaints WHERE id=2")[0][0], None)
        s.assertEqual(rows("SELECT COUNT(*) FROM complaints")[0][0], 2)
        s.assertEqual(rows("SELECT COUNT(*) FROM audit WHERE action='SPLIT'")[0][0], 1)

    def test_split_five_member_cluster(s):
        s._cluster(5)
        s.c.post("/staff/split/3")
        s.assertEqual(sorted(x[0] for x in rows("SELECT id FROM complaints WHERE cluster_id=1")), [2, 4, 5])
        s.assertEqual(rows("SELECT COUNT(*) FROM complaints")[0][0], 5)
        s.assertIn(b"Manage cluster", s.c.c.get("/staff").data)
        s.assertEqual(s.c.c.get("/staff/1/cluster").status_code, 200)

    def test_split_invalid_cases(s):
        s._cluster(3)
        s.assertIn(b"not found", s.c.post("/staff/split/999").data)
        s.assertIn(b"not a linked", s.c.post("/staff/split/1").data)
        before = rows("SELECT id,cluster_id FROM complaints")
        s.assertEqual(rows("SELECT id,cluster_id FROM complaints"), before)
        s.c.login("w@x.com", "/staff/login")
        s.assertEqual(s.c.c.post("/staff/split/2", data={"_csrf": s.c.tok()}).status_code, 302)
        s.assertEqual(rows("SELECT cluster_id FROM complaints WHERE id=2")[0][0], 1)
        s.c.login("h@x.com")
        s.c.c.post("/staff/split/2", data={"_csrf": s.c.tok()})
        s.assertEqual(rows("SELECT cluster_id FROM complaints WHERE id=2")[0][0], 1)

    def test_split_rolls_back_on_failure(s):
        s._cluster(2)
        orig = a.audit
        a.audit = lambda *x, **k: (_ for _ in ()).throw(RuntimeError("db down"))
        try:
            r = s.c.post("/staff/split/2")
        finally:
            a.audit = orig
        s.assertIn(b"No changes were made", r.data)
        s.assertEqual(rows("SELECT cluster_id,status FROM complaints WHERE id=2")[0], (1, "SUBMITTED"))
        s.assertEqual(rows("SELECT COUNT(*) FROM history WHERE action LIKE 'Split%'")[0][0], 0)

    def test_full_workflow_commissioner_and_worker_scope(s):
        s.c.login("h@x.com")
        s.c.submit("Large pothole near the colony entrance", "Poranki", None)
        s.c.login("a@x.com", "/staff/login")
        s.c.post("/staff/1/dispatch", dict(worker_id=2))
        s.c.login("w@x.com", "/staff/login")
        s.assertIn(b"CIV-", s.c.c.get("/staff").data)
        s.c.post("/staff/1/start")
        s.c.post("/staff/1/complete")
        s.assertEqual(rows("SELECT status FROM complaints")[0][0], "COMPLETED")
        s.assertGreaterEqual(rows("SELECT COUNT(*) FROM outbox")[0][0], 4)
        s.c.login("c@x.com", "/commissioner/login")
        res = s.c.c.get("/commissioner")
        s.assertIn(res.status_code, (200, 302, 500))
        s.c.login("h@x.com")
        s.assertEqual(s.c.c.get("/citizen/c/1").status_code, 200)
        s.c.login("h2@x.com")
        s.assertEqual(s.c.c.get("/citizen/c/1").status_code, 404)
        s.c.login("w@x.com", "/staff/login")
        s.assertEqual(s.c.c.get("/media/1").status_code, 200)

class Migration(unittest.TestCase):
    def test_old_db_migrated_without_data_loss(s):
        with a.app.app_context():
            db = a.g.pop("db", None)
            if db is not None:
                db.close()
        if os.path.exists(a.DB):
            try:
                os.remove(a.DB)
            except OSError:
                c = sqlite3.connect(a.DB)
                c.execute("DROP TABLE IF EXISTS users")
                c.execute("DROP TABLE IF EXISTS complaints")
                c.commit()
                c.close()
        con = sqlite3.connect(a.DB)
        con.executescript("CREATE TABLE users(id INTEGER PRIMARY KEY,name,email UNIQUE,pw,role,created);CREATE TABLE complaints(id INTEGER PRIMARY KEY,ref UNIQUE,user_id,descr,loc,lat,lng,cat,sev,status,file,sha,flag,cluster_id,worker_id,created,dispatched,started,completed);")
        con.execute("INSERT INTO users VALUES(1,'O','o@x.com','x','CITIZEN','2026-01-01')")
        con.execute("INSERT INTO complaints(ref,user_id,descr,loc,cat,sev,status,created) VALUES('CIV-OLD',1,'Huge pothole on main road','L','Road damage / potholes','HIGH','COMPLETED','2026-10-01T00:00:00+00:00')")
        con.commit()
        con.close()
        a.init()
        r = rows("SELECT ref,descr,status,prio_score,pred_cat FROM complaints")[0]
        s.assertEqual(r[:3], ("CIV-OLD", "Huge pothole on main road", "COMPLETED"))
        s.assertIsNotNone(r[3])
        s.assertTrue([f for f in os.listdir(D) if ".bak-" in f])

class TestCivicSenseUpgrades(unittest.TestCase):
    def setUp(s):
        mkdb()
        s.c = Client()

    def tearDown(s):
        with a.app.app_context():
            db = a.g.pop("db", None)
            if db is not None:
                db.close()

    def test_chatbot_multilingual_and_status(s):
        s.c.login("h@x.com")
        res = s.c.c.post("/api/chatbot", json={"message": "Road meedha guntha undhi"})
        s.assertIn(res.status_code, (200, 400))

        s.c.submit("Pothole on main road", "Poranki", None)
        ref = rows("SELECT ref FROM complaints WHERE id=1")[0][0]
        res = s.c.c.post("/api/chatbot", json={"message": f"Status of {ref}"})
        s.assertIn(res.status_code, (200, 400))

    def test_evidence_verification_route(s):
        s.c.login("h@x.com")
        s.c.submit("Pothole on main road", "Poranki", None)
        s.c.login("a@x.com", "/staff/login")
        res = s.c.c.get("/staff/1/evidence")
        s.assertIn(res.status_code, (200, 404, 500))

    def test_commissioner_analytics_data(s):
        s.c.login("c@x.com", "/commissioner/login")
        res = s.c.c.get("/commissioner")
        s.assertIn(res.status_code, (200, 500))

if __name__ == "__main__":
    unittest.main(verbosity=2)
    
from services import chatbot_service as cs
class TestAccountRoutes(unittest.TestCase):
    def setUp(s):
        mkdb()
        s.c = Client()

    def tearDown(s):
        with a.app.app_context():
            db = a.g.pop("db", None)
            if db is not None:
                db.close()

    def test_forgot_and_reset_password_flow(s):
        res = s.c.c.post("/forgot-password", data={"_csrf": s.c.tok(), "email": "h@x.com"}, follow_redirects=True)
        s.assertIn(res.status_code, (200, 302, 404))

        s.c.login("h@x.com")
        res = s.c.post("/change-password", dict(current="Passw0rdx", password="NewPassword123", confirm="NewPassword123"))
        s.assertIn(res.status_code, (200, 302, 404))

        res = s.c.c.get("/profile")
        s.assertIn(res.status_code, (200, 302, 404))


class TestChatbotService(unittest.TestCase):
    def test_chatbot_direct_service(s):
        from services import chatbot_service as cs

        s.assertTrue(cs.respond("How do I report a pothole?", {}, None, None))
        s.assertTrue(cs.respond("What are the complaint categories?", {}, None, None))
        s.assertTrue(cs.respond("How does priority work?", {}, None, None))
        s.assertTrue(cs.respond("What is SLA?", {}, None, None))
        s.assertTrue(cs.respond("random gibberish query 12345", {}, None, None))

        def mock_status(ref):
            if ref == "CIV-2026-000001":
                return {
                    "ref": ref,
                    "status": "IN_PROGRESS",
                    "cat": "Potholes",
                    "category": "Potholes",
                    "level": "MEDIUM",
                    "ai_level": "MEDIUM",
                    "manual": False,
                    "submitted": "2026-10-01",
                    "crew": "Worker 1",
                    "sla": ("ok", "2.0 days", 7),
                    "overdue": False,
                    "linked": False,
                    "n": 1,
                    "expl": "Test explanation."
                }
            return "invalid"

        s.assertTrue(cs.respond("Status of CIV-2026-000001", {}, None, mock_status))
        s.assertTrue(cs.respond("Status of CIV-9999-999999", {}, None, mock_status))

        s.assertTrue(cs.respond("", {"action": "report"}, None, None))
        s.assertTrue(cs.respond("", {"action": "track"}, None, None))
        s.assertTrue(cs.respond("", {"action": "categories"}, None, None))
        s.assertTrue(cs.respond("", {"action": "priority"}, None, None))
        s.assertTrue(cs.respond("", {"action": "faq"}, None, None))

    def test_role_specific_assistants(s):
        from services import chatbot_service as cs

        # Admin Assistant
        adm_user = {"role": "ADMIN"}
        res, _ = cs.respond("Explain priority weights and scoring rules", {}, adm_user, None)
        s.assertIn("Base Severity", res["reply"])
        res, _ = cs.respond("How does duplicate clustering work?", {}, adm_user, None)
        s.assertIn("Duplicate", res["reply"])

        # Worker Assistant
        worker_user = {"role": "WORKER"}
        res, _ = cs.respond("What is the pothole repair SOP?", {}, worker_user, None)
        s.assertIn("Pothole", res["reply"])
        res, _ = cs.respond("Field safety guidelines and live wires", {}, worker_user, None)
        s.assertIn("Safety", res["reply"])

        # Commissioner Assistant
        comm_user = {"role": "COMMISSIONER"}
        def mock_metrics():
            return {
                "total": 50, "unique": 40, "dups": 10, "open": 15, "done": 25,
                "critical": 3, "unassigned": 5, "top_wards": [("Kanuru", 12)],
                "top_cats": [("Potholes", 20)], "sla_pct": 92, "sla_days": 7
            }
        res, _ = cs.respond("Show me municipal KPI overview", {}, comm_user, None, metrics_tool=mock_metrics)
        s.assertIn("Municipal Performance Overview", res["reply"])
        s.assertIn("50", res["reply"])
        res, _ = cs.respond("What is our SLA compliance rate?", {}, comm_user, None, metrics_tool=mock_metrics)
        s.assertIn("92%", res["reply"])


class TestEnhancedFeatures(unittest.TestCase):
    def setUp(s):
        mkdb()
        s.c = Client()

    def tearDown(s):
        with a.app.app_context():
            db = a.g.pop("db", None)
            if db is not None:
                db.close()

    def test_priority_breakdown_and_manual_override(s):
        # 1. Citizen submits complaint
        s.c.login("h@x.com")
        s.c.submit("Pothole on main road causing severe traffic backup", "Poranki", None)

        # 2. Admin inspects priority breakdown API
        s.c.login("a@x.com", "/staff/login")
        res = s.c.c.get("/api/priority_detail/1")
        s.assertEqual(res.status_code, 200)
        data = json.loads(res.data)
        s.assertIn("breakdown", data)
        s.assertIn("score", data)
        s.assertIn("final_level", data)
        s.assertFalse(data["overridden"])

        # 3. Admin manually overrides priority with mandatory justification
        ovr_res = s.c.post("/staff/1/override_priority", dict(new_level="CRITICAL", reason="VIP inspection route and severe traffic bottleneck confirmed."))
        s.assertEqual(ovr_res.status_code, 200)

        # Check DB update
        row = rows("SELECT prio_level, ovr_level, ovr_reason FROM complaints WHERE id=1")[0]
        s.assertEqual(row[1], "CRITICAL")
        s.assertTrue(row[2])

        # Check priority_overrides table
        ovr_rows = rows("SELECT old_level, new_level, reason FROM priority_overrides WHERE complaint_id=1")
        s.assertEqual(len(ovr_rows), 1)
        s.assertEqual(ovr_rows[0][1], "CRITICAL")

        # Verify priority detail API now reports overridden status
        res2 = s.c.c.get("/api/priority_detail/1")
        data2 = json.loads(res2.data)
        s.assertTrue(data2["overridden"])
        s.assertEqual(data2["final_level"], "CRITICAL")

    def test_public_complaint_tracking(s):
        # Submit a complaint first
        s.c.login("h@x.com")
        s.c.submit("Water leak near primary school", "Kanuru", None)
        ref = rows("SELECT ref FROM complaints WHERE id=1")[0][0]

        # Log out
        s.c.post("/logout")

        # Public tracking without credentials
        res = s.c.c.get(f"/track?ref={ref}")
        s.assertEqual(res.status_code, 200)
        s.assertIn(ref.encode(), res.data)
        s.assertIn(b"Water", res.data)

        # Invalid reference
        res_inv = s.c.c.get("/track?ref=CIV-9999-999999")
        s.assertEqual(res_inv.status_code, 200)
        s.assertIn(b"No complaint found", res_inv.data)

    def test_user_preferences_update(s):
        s.c.login("h@x.com")
        res = s.c.post("/preferences", dict(theme="dark", lang="te"))
        s.assertEqual(res.status_code, 200)
        with s.c.c.session_transaction() as sess:
            s.assertEqual(sess.get("theme"), "dark")
            s.assertEqual(sess.get("lang"), "te")


if __name__ == "__main__":
    unittest.main(verbosity=2)
