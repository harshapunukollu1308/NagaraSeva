"""Multilingual complaint categorisation.
Mode 1 (preferred): BGE-M3 embeddings (pip install sentence-transformers; model BAAI/bge-m3, ~2 GB download). Cosine similarity of the complaint
against each category's description + multilingual examples; best score below CATEGORY_THRESHOLD -> 'Other Municipal Issue' + admin review.
Mode 2 (fallback when the model is not installed/loadable): multilingual lexicon (English, Telugu, Hindi, Tinglish, Hinglish). Always labelled 'lexicon-fallback'.
CATEGORY_THRESHOLD (default 0.30) is an INITIAL value. Validate it: collect 200+ real labelled complaints, hold out a test set, sweep thresholds 0.20-0.60,
and pick the one that meets your target precision (e.g. 90% of auto-accepted labels correct) while keeping the review queue manageable. Re-check per language."""
import os, re, logging
os.environ.setdefault("HF_HUB_OFFLINE", "1")
log = logging.getLogger("civicsense.text")
OTHER = "Other Municipal Issue"
THRESHOLD = float(os.getenv("CATEGORY_THRESHOLD", "0.30"))
C = lambda name, desc, ex, lex: dict(name=name, description=desc, examples=ex, lexicon=lex)
CATEGORY_DEFS = [  # list order = tie-break order in fallback mode (specific before generic)
 C("Potholes", "Pothole, pit or hole in the road surface", ["There is a large pothole near the school", "Road meedha pedda guntha undhi", "రహదారిపై పెద్ద గుంత ఉంది", "Road par bahut bada pothole hai", "सड़क में गड्ढा है"],
   r"pothole|guntha|gunta|gaddha|khadda|గుంత|గుంతలు|गड्ढा|गड्ढे"),
 C("Drainage", "Blocked or overflowing drain, gutter or storm water drain", ["Drainage is overflowing near the colony", "Drain overflow aindi, naala block ayyindi", "కాలువ పొంగిపోతోంది", "नाली बंद है और बह रही है"],
   r"drain|gutter|naala|nala\b|naali|kaluva|కాలువ|డ్రైనేజీ|नाला|नाली|ड्रेनेज"),
 C("Sewage", "Sewage overflow, sewer line or manhole problem", ["Sewage water is coming out of the manhole", "Murugu neellu road meedha vasthunnayi", "మురుగు నీరు రోడ్డుపై ప్రవహిస్తోంది", "सीवर का गंदा पानी बह रहा है"],
   r"sewage|sewer|manhole|murugu|మురుగు|మ్యాన్‌హోల్|सीवर|gandha pani|गंदा पानी"),
 C("Waterlogging", "Rain water standing on roads, flooding, waterlogging", ["Rain water has stagnated on the road", "Neellu nilichipoyayi, road lo water logging", "వర్షపు నీరు నిలిచిపోయింది", "सड़क पर जलभराव हो गया है"],
   r"waterlog|flood|stagnant|logging|neellu nilichi|నీరు నిలిచి|నీళ్లు నిలిచి|जलभराव|paani bhar|pani jama|पानी भर"),
 C("Garbage collection", "Garbage not collected, waste dumped in public places", ["Garbage has not been collected for days", "Chetta teeskelladam ledu, kachra pile ayyindi", "చెత్త ఎత్తడం లేదు", "कचरा कई दिन से उठा नहीं है"],
   r"garbage|waste|trash|kachra|kachda|dustbin|dumping|chetta|chettha|kuppa|చెత్త|कचरा|कूड़ा|kooda"),
 C("Water leakage / supply", "Drinking water pipe leakage, no or dirty water supply", ["Water pipe is leaking on the street", "Water 2 days nundi raavatledu", "నల్లా నుండి నీరు రావడం లేదు", "पानी की पाइप लीक हो रही है, सप्लाई नहीं आ रही"],
   r"water|leak|pipeline|\bpipe|supply|neellu|neeru|నీరు|నీళ్లు|నల్లా|पानी|\bpani\b|नल|borewell|tap\b"),
 C("Streetlights", "Street light not working, broken lamp post, dark street", ["Street light is not working in our lane", "Veedhi deepam veligatledu", "వీధి దీపాలు వెలగడం లేదు", "गली की बत्ती खराब है"],
   r"street ?light|streetlight|lamp post|lamp\b|veedhi deepam|veliga|వీధి దీపం|వీధి దీపాలు|వీధి లైట్|बत्ती|batti|स्ट्रीट लाइट|light (is |are )?(not|off|broken)"),
 C("Electricity problems", "Electric transformer, wires, pole or power supply fault", ["Transformer is sparking near the school", "Current poyindhi 1 day nundi", "విద్యుత్ తీగలు వేలాడుతున్నాయి", "बिजली का तार टूट गया है"],
   r"electric|current|transformer|wires?\b|\bpoles?\b|spark|power cut|bijli|karent|కరెంట్|విద్యుత్|కరెంటు|बिजली|तार|shock|ట్రాన్స్‌ఫార్మర్|ट्रांसफार्मर"),
 C("Dead animal removal", "Dead animal carcass lying in a public place", ["A dead dog is lying on the road", "Chanipoyina kukka road meedha undi", "చనిపోయిన కుక్క రోడ్డుపై ఉంది", "मरा हुआ जानवर सड़क पर पड़ा है"],
   r"dead|carcass|chanipo|చనిపోయ|మృత|mrutha|मरा|मृत"),
 C("Stray animals", "Stray dogs, cattle or monkeys causing nuisance or danger", ["Stray dogs are attacking people", "Kukkalu vishayam, rastha lo pashuvulu", "వీధి కుక్కల బెడద ఉంది", "आवारा कुत्तों का आतंक है"],
   r"stray|\bdogs?\b|cattle|\bcows?\b|monkey|buffalo|kukka|pashuvu|కుక్క|పశువు|కోతి|आवारा|कुत्त|गाय|बंदर"),
 C("Fallen trees", "Fallen tree or broken branch blocking road or footpath", ["A tree has fallen across the road", "Chettu padipoyindi, road block ayyindi", "చెట్టు కూలిపోయింది", "पेड़ गिर गया है"],
   r"\btrees?\b|branch|chettu|చెట్టు|पेड़|ped gir"),
 C("Park maintenance", "Public park, garden or playground not maintained", ["The park is not maintained and benches are broken", "Park lo plants endipoyayi", "పార్కులో ఆట వస్తువులు పాడయ్యాయి", "पार्क की देखभाल नहीं हो रही"],
   r"\bpark\b|garden|playground|bench|udyan|పార్కు|ఉద్యానవనం|पार्क|बगीचा"),
 C("Encroachments", "Illegal encroachment on road, footpath or public land", ["Shops have encroached on the footpath", "Footpath ni aakramana chesaru", "ఫుట్‌పాత్ ఆక్రమణ జరిగింది", "फुटपाथ पर अतिक्रमण हो गया है"],
   r"encroach|illegal (shop|construction|structure|building)|akramana|ఆక్రమణ|अतिक्रमण|atikraman"),
 C("Noise pollution", "Excessive loud noise from speakers, music or machinery", ["Loud speakers are playing all night", "Speaker sound chala ekkuva undi", "అధిక శబ్దం వస్తోంది", "रात भर तेज आवाज में स्पीकर बज रहे हैं"],
   r"noise|loud|speaker|\bdj\b|శబ్ద|ధ్వని|शोर|awaaz|आवाज"),
 C("Public infrastructure damage", "Damaged bridge, culvert, bus shelter, compound wall or public building", ["The culvert near the bus stop is broken", "Bridge railing viriginadi", "వంతెన పాడైపోయింది", "पुल टूट गया है"],
   r"bridge|culvert|bus ?stop|bus shelter|compound wall|public building|signboard|వంతెన|పుల్|पुल|पुलिया"),
 C("Road damage", "Damaged road surface, cracks, broken footpath or pavement", ["The road is badly damaged", "Road chala damage ayyindi", "రహదారి పాడైపోయింది", "सड़क टूटी हुई है"],
   r"\broad|rahadari|roddu|రహదారి|రోడ్డు|सड़क|sadak|asphalt|crack|footpath|pavement|tar road"),
]
CATEGORY_NAMES = [c["name"] for c in CATEGORY_DEFS] + [OTHER]
_S = {"tried": False, "m": None, "emb": None}
def get_model():
    if not _S["tried"]:
        _S["tried"] = True
        if os.getenv("USE_EMBEDDINGS", "1") != "0":
            try:
                from sentence_transformers import SentenceTransformer
                m = SentenceTransformer(os.getenv("EMBED_MODEL", "BAAI/bge-m3"))
                _S["emb"] = {c["name"]: m.encode([c["description"]] + c["examples"], normalize_embeddings=True) for c in CATEGORY_DEFS}; _S["m"] = m
            except Exception as e: log.warning("Embedding model unavailable (%s); using lexicon fallback", e)
    return _S["m"]

def classify(text):
    """-> dict(category, score 0-1, method, review_required, top=[(name,score)x3]). Never raises."""
    m = get_model()
    if m is not None:
        try:
            v = m.encode([text], normalize_embeddings=True)[0]
            sc = sorted(((float((e @ v).max()), n) for n, e in _S["emb"].items()), reverse=True)
            best = sc[0]; low = best[0] < THRESHOLD
            return dict(category=OTHER if low else best[1], score=round(best[0], 3), method="bge-m3", review_required=low, top=[(n, round(s, 3)) for s, n in sc[:3]])
        except Exception as e: log.error("embedding classification failed, using lexicon: %s", e)
    t = text.lower(); hits = [(len(re.findall(c["lexicon"], t)), i, c["name"]) for i, c in enumerate(CATEGORY_DEFS)]
    hits.sort(key=lambda x: (-x[0], x[1])); top = hits[0]
    if top[0] == 0: return dict(category=OTHER, score=0.0, method="lexicon-fallback", review_required=True, top=[])
    score = round(min(.9, .45 + .1 * (top[0] - 1)), 2)
    return dict(category=top[2], score=score, method="lexicon-fallback", review_required=score < THRESHOLD, top=[(n, h) for h, _, n in hits[:3] if h])
