"""CivicSense analysis helpers. Pure functions (no DB) so they can be unit tested.
Semantic mode needs: pip install sentence-transformers  and  set EMBED_MODEL (e.g. paraphrase-multilingual-MiniLM-L12-v2).
Without it every result is labelled 'rule-based' / 'lexical'; nothing is presented as AI when it is not."""
import os, re, math, logging
from datetime import datetime
from difflib import SequenceMatcher

log = logging.getLogger("civicsense.analysis")
from services import text_service
from services.text_service import OTHER, CATEGORY_NAMES
ALL_CATS = CATEGORY_NAMES
PERSONAL = r"\b(neighbou?r|husband|wife|salary|landlord|boyfriend|girlfriend|divorce|loan|family dispute)\b"
SEV_ORDER = ["LOW", "MEDIUM", "HIGH", "CRITICAL"]
DUP_HIGH = float(os.getenv("DUP_HIGH", "0.85")); DUP_MED = float(os.getenv("DUP_MED", "0.60"))
def personal(t): return bool(re.search(PERSONAL, t.lower()))

# ---- semantic helpers (model shared with services/text_service) ----
def _embedder(): return text_service.get_model()
def _cos(a, b): return float((a * b).sum() / (((a * a).sum() ** .5) * ((b * b).sum() ** .5) + 1e-9))
def classify(text):
    """-> (category, score, method); full detail via services.text_service.classify"""
    r = text_service.classify(text); return r["category"], r["score"], r["method"]

CRITW = r"spark|live wire|electrocut|electrical fire|transformer (damage|blast|burst|fire)|short circuit|structural (damage|failure)|building collapse|burst|open manhole|collapse|contaminat|accident|injur|sewage|మంటలు|आग"
HIGHW = r"huge|large|big|deep|major|serious|overflow|blocked|struggl|flood|stagnant|pedda|bahut bada|పెద్ద|बहुत बड़ा|बड़ा"
LOWW = r"\b(small|minor|slight|tiny|little|chinna|chhota)\b|చిన్న|छोटा"
def severity(text):
    t = text.lower()
    return "CRITICAL" if re.search(CRITW, t) else "HIGH" if re.search(HIGHW, t) else "LOW" if re.search(LOWW, t) else "MEDIUM"

NEG = r"worst|terrible|horrible|pathetic|disgust|fed up|useless|nobody|ignored|suffer|angry|irritat|frustrat|again and again|unbearable|hate"
URG = r"urgent|immediately|emergency|asap|danger|please help|accident|children|afraid|fear|risk"
POS = r"thank|appreciate|good work|happy|great|satisfied"
CON = r"worried|worry|concern|problem|difficult|struggl"
def sentiment(text):
    t = text.lower(); n, p = len(re.findall(NEG, t)), len(re.findall(POS, t))
    flags = [k for k, pat in (("frustration", NEG), ("urgency/fear", URG), ("concern", CON)) if re.search(pat, t)]
    s = round((p - n) / (p + n + 1), 2) if (p or n) else 0.0
    label = "negative" if s < -.2 else "positive" if s > .2 else "neutral"
    if label == "neutral" and flags: label = "negative" if "frustration" in flags else "neutral"
    return dict(label=label, score=s, expl="Lexicon-based (not a trained model). Flags: " + (", ".join(flags) or "none") + ". Not used for priority.")

def level_of(score): return "LOW" if score < 30 else "MEDIUM" if score < 50 else "HIGH" if score < 75 else "CRITICAL"
SCALE_HI = r"school|hospital|clinic|main road|highway|junction|bus stand|bus stop|bus station|market|bazaar|pedda road|పాఠశాల|స్కూల్|ఆసుపత్రి|aspatri|బస్టాండ్|మార్కెట్|स्कूल|अस्पताल|मुख्य सड़क|बस स्टैंड"
SCALE_MID = r"colony|resident|houses?|street|area|people|famil|locality|mohalla|gali|kaalani|కాలనీ|ఇళ్ల|వీధి|కుటుంబ|मोहल्ला|कॉलोनी|गली|घरों"
DUR = [(r"(\d+(?:\.\d+)?)\s*(?:days?|din|rojulu|roju|రోజులు|రోజు|दिन)", 1.0), (r"(\d+(?:\.\d+)?)\s*(?:hours?|hrs?|ghante|ghanta|gantalu|గంటలు|గంట|घंटे)", 1 / 24)]
def duration_days(text):
    """Reported duration in days from English/Telugu/Hindi/transliterated phrases, or None."""
    t = text.lower(); best = None
    for p, k in DUR:
        for m in re.finditer(p, t): best = max(best or 0, float(m.group(1)) * k)
    if re.search(r"since yesterday|yesterday|kal se|ninna|నిన్న|कल से", t): best = max(best or 0, 1.0)
    if re.search(r"(a|one|1) week|hafta|vaaram|వారం|हफ्ते|सप्ताह", t): best = max(best or 0, 7.0)
    return best
def sla_for(cat):
    import json
    try: return float(json.loads(os.getenv("SLA_JSON", "{}")).get(cat, os.getenv("SLA_DAYS", "7")))
    except Exception: return 7.0

def prio(text, sev, n_users, age_days, sla_days):
    """Weighted 0-100: severity 30, safety 25, impact/scale 20, citizen consensus 15, SLA urgency 10. Sentiment is NOT an input."""
    t = text.lower(); notes = []
    f = {"severity": {"LOW": 4, "MEDIUM": 12, "HIGH": 22, "CRITICAL": 30}[sev]}
    f["safety"] = 25 if re.search(CRITW, t) else 16 if re.search(r"vehicle|accident|child|school|elderly|slippery|electric|disease|health|mosquito|stagnant|overflow|fall|injur|fire|shock|ప్రమాదం|pramadam|खतरा|khatra|दुर्घटना", t) else 0
    scale = 16 if re.search(SCALE_HI, t) else 10 if re.search(SCALE_MID, t) else 0
    d = duration_days(text); dp = 0 if d is None else 10 if d >= 7 else 8 if d >= 3 else 4 if d >= 1 else 0
    f["impact"] = min(20, scale + dp)
    if not scale and d is None: notes.append("affected area/people and duration not stated, so impact = 0")
    f["frequency"] = min(15, (n_users - 1) * 5)
    f["time"] = min(10, int(10 * max(age_days, 0) / max(sla_days, 1)))
    score = sum(f.values())
    if sev == "CRITICAL" and score < 75: score = 75; notes.append("urgent-safety floor applied (verify on site)")
    return dict(score=score, level=level_of(score), factors=f, explanation=(
        f"Severity {sev} {f['severity']}/30; safety {f['safety']}/25; impact {f['impact']}/20" + (f" (reported duration ~{d:g} d)" if d is not None else "") +
        f"; {n_users} distinct citizen(s) {f['frequency']}/15; pending {age_days:.1f}d of {sla_days:g}d SLA {f['time']}/10." + "".join(" " + n + "." for n in notes)))

# ---- duplicates ----
def dist(a, b):
    p1, p2 = math.radians(a[0]), math.radians(b[0]); dl = math.radians(b[1] - a[1])
    h = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371000 * math.asin(math.sqrt(h))
def norm(loc): return re.sub(r"[^a-z]", "", re.sub(r"\b(house|h\.?\s?no|near|no)\b\s*\d*", "", loc.lower()))
_STOP = set("the is are a an in on at of to near and with this that it for from by there".split())
def _tok(s): return {w[:5] for w in re.findall(r"[a-z]+", s.lower()) if w not in _STOP}
def text_sim(a, b):
    m = _embedder()
    if m:
        try: return max(0.0, _cos(m.encode(a), m.encode(b))), "semantic"
        except Exception as e: log.error("semantic sim failed: %s", e)
    ta, tb = _tok(a), _tok(b)
    return max(len(ta & tb) / (len(ta | tb) or 1), SequenceMatcher(None, a.lower(), b.lower()).ratio()), "lexical"

def dup_score(a, b):
    """a,b: dicts descr,cat,lat,lng,loc,created. Missing GPS is never treated as distance 0."""
    reasons = []; d = None; auto_ok = False
    sim, how = text_sim(a["descr"], b["descr"]); same_cat = a["cat"] == b["cat"]
    if a["lat"] is not None and b["lat"] is not None:
        d = dist((a["lat"], a["lng"]), (b["lat"], b["lng"])); loc = 1.0 if d <= 100 else max(0.0, 1 - (d - 100) / 400)
        reasons.append(f"GPS distance {d:.0f} m")
    elif norm(a["loc"]) and norm(a["loc"]) == norm(b["loc"]):
        loc = 0.8; reasons.append("same typed locality (no GPS on one or both reports)")
    else: loc = 0.0; reasons.append("location differs or unknown")
    gap = abs((datetime.fromisoformat(a["created"]) - datetime.fromisoformat(b["created"])).total_seconds()) / 86400
    tm = 1.0 if gap <= 14 else 0.5 if gap <= 60 else 0.0
    conf = .40 * loc + .20 * same_cat + .30 * sim + .10 * tm
    if loc == 0: conf = min(conf, .5)
    if d is not None and d > 500: conf = min(conf, .3); reasons.append("more than 500 m apart: treated as separate issues")
    if not same_cat: conf = min(conf, .84); reasons.append("categories differ: needs human review")
    auto_ok = same_cat and loc >= .8 and (d is not None or loc == .8)
    reasons.append(f"{how} text similarity {sim:.2f}")
    return dict(conf=round(conf, 3), sim=round(sim, 3), sim_method=how, dist=None if d is None else round(d), cat_same=same_cat, auto_ok=auto_ok, reasons=reasons)
