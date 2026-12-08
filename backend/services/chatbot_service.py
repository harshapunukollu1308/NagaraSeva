"""Nagara Seva role-specific assistant service.
Rule-based, deterministic NLP: Telugu/Hindi/English guidance, complaint tracking,
operational analysis, field SOP checklists, and municipal KPI querying.
Complaint data and live database metrics come ONLY through injected callbacks (ownership-checked and parameter-safe).
"""
import re
from analysis import personal, duration_days, severity
from services import text_service
from services.text_service import OTHER, CATEGORY_DEFS

REF = re.compile(r"\bCIV-\d{4}-\d{6}\b", re.I)
LOOSE = re.compile(r"\bCIV-[\w-]+", re.I)
TE_ROM = re.compile(r"\b(meedha|meeda|undhi|undi|ayindi|ayyindi|aindi|cheyatledu|cheyyatledu|ledu|ledhu|vasthundhi|vastundi|ekkuva|chala|naaku|naa|nenu|mee|enti|emiti|kavali|cheppandi|cheyandi|sthiti|phiryadu|firyadu|guntha|gunta|veedhi|neellu|neeru|nundi|poyindhi|veligatledu|aipoyindi|pothundi|raavatledu|cheyyali|cheyali|ela|ekkada|eppudu|enni|emaindi)\b", re.I)
HI_ROM = re.compile(r"\b(hai|hain|hu|ho|par|mera|meri|mere|ka|ki|ke|kya|nahi|nahin|bahut|bahot|kab|karo|kijiye|kripya|shikayat|sadak|kachra|mujhe|batao|batayiye|kaise|wala|wali|abhi|kitna|kitne|din|se|aur|hua|hui|gaya|gayi|band|kharab|paas|yahan|wahan)\b", re.I)

def detect(text):
    """-> (lang, style) ; style in english|telugu|hindi|tinglish|hinglish|neutral"""
    te = sum(0x0C00 <= ord(c) <= 0x0C7F for c in text)
    hi = sum(0x0900 <= ord(c) <= 0x097F for c in text)
    if te or hi: return ("te", "telugu") if te >= hi else ("hi", "hindi")
    t, h = len(TE_ROM.findall(text)), len(HI_ROM.findall(text))
    if t > h: return "te", "tinglish"
    if h > t: return "hi", "hinglish"
    if t == h and t > 0: return "en", "english"
    return ("en", "english") if re.search(r"[A-Za-z]{3,}", re.sub(REF, "", text)) else ("en", "neutral")

def m(en, hi, te): return dict(en=en, hi=hi, te=te)

MSG = {
 "greet": m("Hello! I am the Nagara Seva assistant. I can help you track a complaint, pick a category, and write a clear description. I understand English, Telugu, Hindi and Roman-script mixes of them.",
            "नमस्ते! मैं Nagara Seva सहायक हूँ। मैं शिकायत ट्रैक करने, श्रेणी चुनने और स्पष्ट विवरण लिखने में मदद कर सकता हूँ। मैं अंग्रेज़ी, तेलुगु, हिंदी और रोमन लिपि में मिश्रित भाषा समझता हूँ।",
            "నమస్తే! నేను Nagara Seva సహాయకుడిని. ఫిర్యాదును ట్రాక్ చేయడం, వర్గం ఎంచుకోవడం మరియు స్పష్టమైన వివరణ రాయడంలో సహాయం చేయగలను. ఇంగ్లీష్, తెలుగు, హిందీ మరియు రోమన్ అక్షరాల మిశ్రమ భాష అర్థమవుతుంది."),
 "need_ref": m("Please send your complaint reference number, for example CIV-2026-000001.", "कृपया अपनी शिकायत की संदर्भ संख्या भेजें, जैसे CIV-2026-000001।", "దయచేసి మీ ఫిర్యాదు రిఫరెన్స్ నంబర్ పంపండి, ఉదా. CIV-2026-000001."),
 "bad_ref": m("That does not look like a valid reference. It should look like CIV-2026-000001.", "यह मान्य संदर्भ संख्या नहीं लगती। यह CIV-2026-000001 जैसी होनी चाहिए।", "ఇది సరైన రిఫరెన్స్ నంబర్‌లా లేదు. ఇది CIV-2026-000001 లాగా ఉండాలి."),
 "anon": m("To see complaint details, please log in with the citizen account that submitted it. Without logging in you can use the public tracker, which shows only the status.",
           "शिकायत का विवरण देखने के लिए उसी नागरिक खाते से लॉगिन करें जिससे शिकायत दर्ज की गई थी। बिना लॉगिन के आप सार्वजनिक ट्रैकर इस्तेमाल कर सकते हैं, जो केवल स्थिति दिखाता है।",
           "ఫిర్యాదు వివరాలు చూడటానికి ఫిర్యాదు చేసిన పౌర ఖాతాతో లాగిన్ అవ్వండి. లాగిన్ లేకుండా పబ్లిక్ ట్రాకర్ వాడవచ్చు; అది స్థితిని మాత్రమే చూపిస్తుంది."),
 "denied": m("I could not find a complaint with that reference that you are allowed to view. Please check the number, or log in with the account that submitted it.",
             "इस संदर्भ संख्या की कोई ऐसी शिकायत नहीं मिली जिसे आप देख सकते हैं। कृपया संख्या जाँचें या उसी खाते से लॉगिन करें जिससे शिकायत दर्ज हुई।",
             "ఆ రిఫరెన్స్‌తో మీరు చూడటానికి అనుమతి ఉన్న ఫిర్యాదు కనబడలేదు. నంబర్ సరిచూడండి లేదా ఫిర్యాదు చేసిన ఖాతాతో లాగిన్ అవ్వండి."),
 "status": m("Complaint {ref}: category {cat}. Status: {status}. Submitted {date}. {crew}. Target: {sla}.", "शिकायत {ref}: श्रेणी {cat}। स्थिति: {status}। दर्ज की गई {date}। {crew}। लक्ष्य: {sla}।", "ఫిర్యాదు {ref}: వర్గం {cat}. స్థితి: {status}. సమర్పించిన తేదీ {date}. {crew}. లక్ష్యం: {sla}."),
 "crew_y": m("A municipal crew is assigned", "नगरपालिका दल नियुक्त है", "మున్సిపల్ బృందం కేటాయించబడింది"),
 "crew_n": m("No crew assigned yet", "अभी कोई दल नियुक्त नहीं", "ఇంకా బృందం కేటాయించలేదు"),
 "prio": m("Priority: {lvl}{manual}. {expl}", "प्राथमिकता: {lvl}{manual}। {expl}", "ప్రాధాన్యత: {lvl}{manual}. {expl}"),
 "manual": m(" (adjusted by a municipal officer; suggested {ai})", " (नगरपालिका अधिकारी द्वारा बदली गई; सुझाव {ai})", " (మున్సిపల్ అధికారి మార్చారు; సూచన {ai})"),
 "linked": m("This report is linked to other reports about the same issue, so one crew handles it.", "यह रिपोर्ट उसी समस्या की अन्य रिपोर्टों से जुड़ी है, इसलिए एक ही दल इसे संभालता है।", "ఈ నివేదిక అదే సమస్య గురించిన ఇతర నివేదికలతో కలపబడింది, కాబట్టి ఒకే బృందం దీన్ని చూస్తుంది."),
 "count": m("Reports in this issue: {n}.", "इस समस्या में रिपोर्टें: {n}।", "ఈ సమస్యలో నివేదికలు: {n}."),
 "howto": m("To report an issue: 1) Log in or register as a citizen. 2) Open Submit Complaint. 3) Describe the problem (max 150 characters). 4) Add location. 5) Attach evidence. 6) Submit. I cannot submit it for you.",
            "समस्या दर्ज करने के लिए: 1) नागरिक के रूप में लॉगिन या पंजीकरण करें। 2) शिकायत दर्ज करें खोलें। 3) समस्या लिखें। 4) स्थान लिखें या नक्शे पर चुनें। 5) फ़ोटो/वीडियो जोड़ें। 6) जमा करें। मैं आपकी ओर से जमा नहीं कर सकता।",
            "సమస్యను నమోదు చేయడానికి: 1) పౌరుడిగా లాగిన్ లేదా నమోదు చేసుకోండి. 2) ఫిర్యాదు సమర్పించు తెరవండి. 3) సమస్యను వివరించండి. 4) స్థానాన్ని జోడించండి. 5) సాక్ష్యం జోడించండి. 6) సమర్పించండి. నేను మీ తరపున సమర్పించలేను."),
 "cats": m("I can help with: potholes, road damage, drainage, sewage, waterlogging, garbage, water leakage or supply, streetlights, electricity problems, stray animals, fallen trees, park maintenance, encroachments, and damaged infrastructure.",
           "मैं इनमें मदद कर सकता हूँ: गड्ढे, सड़क की क्षति, नाली, सीवर, जलभराव, कचरा, पानी का रिसाव या आपूर्ति, स्ट्रीट लाइट, बिजली की समस्या, आवारा पशु, गिरे पेड़, और क्षतिग्रस्त ढाँचा।",
           "నేను వీటిలో సహాయం చేయగలను: గుంతలు, రోడ్డు నష్టం, డ్రైనేజీ, మురుగు, నీటి నిలువ, చెత్త, నీటి లీకేజీ లేదా సరఫరా, వీధి దీపాలు, విద్యుత్ సమస్యలు, వీధి జంతువులు, కూలిన చెట్లు, మరియు పాడైన ప్రజా సదుపాయాలు."),
 "prio_help": m("Operational priority is determined automatically based on public safety hazards, school/hospital vicinity, affected area, and SLA targets.",
                "परिचालन प्राथमिकता सार्वजनिक सुरक्षा जोखिमों, स्कूल/अस्पताल निकटता, प्रभावित क्षेत्र और लक्ष्य समय के आधार पर निर्धारित की जाती है।",
                "ప్రజా భద్రతా ప్రమాదాలు, పాఠశాల/ఆసుపత్రి సామీప్యత, ప్రభావిత ప్రాంతం మరియు గడువు ఆధారంగా ప్రాధాన్యత నిర్ణయించబడుతుంది."),
 "dup_help": m("If someone nearby already reported the same problem, your report may be linked so one crew fixes it once. Your report is kept and you still get updates.",
               "यदि पास में किसी ने वही समस्या पहले दर्ज की है, तो आपकी रिपोर्ट उससे जोड़ी जा सकती है ताकि एक ही दल उसे ठीक करे। आपकी रिपोर्ट सुरक्षित रहती है और आपको अपडेट मिलते रहते हैं।",
               "దగ్గరలో ఎవరైనా అదే సమస్యను ఇప్పటికే నివేదించి ఉంటే, మీ నివేదికను వారితో కలపవచ్చు; అప్పుడు ఒకే బృందం ఒకసారి సరిచేస్తుంది. మీ నివేదిక భద్రంగా ఉంటుంది, మీకు అప్‌డేట్లు వస్తూనే ఉంటాయి."),
 "nosub": m("I cannot submit a complaint for you. I can help you write it, then you submit it yourself in the form so you stay in control.",
             "मैं आपकी ओर से शिकायत जमा नहीं कर सकता। मैं लिखने में मदद कर सकता हूँ, फिर आप फ़ॉर्म में खुद जमा करें।",
             "నేను మీ తరపున ఫిర్యాదు సమర్పించలేను. రాయడంలో సహాయం చేయగలను; తర్వాత మీరే ఫారమ్‌లో సమర్పించండి."),
 "personal": m("This looks like a personal matter. Nagara Seva handles only municipal issues such as roads, drainage, water, garbage and streetlights.",
               "यह निजी मामला लगता है। Nagara Seva केवल नगरपालिका संबंधी समस्याएँ देखता है, जैसे सड़क, नाली, पानी, कचरा और स्ट्रीट लाइट।",
               "ఇది వ్యక్తిగత విషయంలా ఉంది. Nagara Seva రోడ్లు, డ్రైనేజీ, నీరు, చెత్త, వీధి దీపాల వంటి మున్సిపల్ సమస్యలను మాత్రమే చూస్తుంది."),
 "fallback": m("I did not understand that. I can track a complaint, explain categories, answer common questions, or help you describe a problem.",
              "मैं यह समझ नहीं पाया। मैं शिकायत ट्रैक कर सकता हूँ, श्रेणियाँ समझा सकता हूँ, या समस्या लिखने में मदद कर सकता हूँ।",
              "నాకు అర్థం కాలేదు. నేను ఫిర్యాదును ట్రాక్ చేయగలను, వర్గాలను వివరించగలను, లేదా సమస్యను వివరించడంలో సహాయం చేయగలను."),
 "d_cat": m("This sounds like: {cat} ({how}, score {score}%). Municipal staff will confirm the category.",
            "यह लगता है: {cat} ({how}, स्कोर {score}%)। श्रेणी की पुष्टि नगरपालिका कर्मचारी करेंगे।",
            "ఇది ఇలా అనిపిస్తోంది: {cat} ({how}, స్కోరు {score}%). వర్గాన్ని మున్సిపల్ సిబ్బంది నిర్ధారిస్తారు."),
 "d_unsure": m("I could not tell which municipal issue this is. Please say what you see, where it is and how long it has been there.",
              "मैं समझ नहीं पाया कि यह कौन-सी नगरपालिका समस्या है। कृपया बताइए आप क्या देख रहे हैं, यह कहाँ है और कब से है।",
              "ఇది ఏ మున్సిపల్ సమస్యో నాకు తెలియలేదు. మీరు ఏమి చూస్తున్నారో, ఎక్కడ ఉందో, ఎంతకాలంగా ఉందో చెప్పండి."),
 "d_intro": m("To make your complaint clearer, please tell me:", "शिकायत को और स्पष्ट बनाने के लिए कृपया बताइए:", "ఫిర్యాదును మరింత స్పష్టంగా చేయడానికి దయచేసి చెప్పండి:"),
 "q_where": m("Where exactly is it? Colony, street, landmark or house number.", "यह ठीक कहाँ है? कॉलोनी, गली, पास की पहचान या मकान नंबर।", "ఇది ఖచ్చితంగా ఎక్కడ ఉంది? కాలనీ, వీధి, ల్యాండ్‌మార్క్ లేదా ఇంటి నంబర్."),
 "q_since": m("Since when has it been like this?", "यह कब से ऐसा है?", "ఇది ఎప్పటి నుండి ఇలా ఉంది?"),
 "q_how": m("How big or dangerous is it (size, near a school or main road, vehicles or people at risk)?", "यह कितना बड़ा या खतरनाक है (आकार, स्कूल या मुख्य सड़क के पास, वाहन या लोग जोखिम में)?", "ఇది ఎంత పెద్దది లేదా ప్రమాదకరం (పరిమాణం, పాఠశాల లేదా ప్రధాన రహదారి దగ్గర, వాహనాలు లేదా ప్రజలకు ప్రమాదం)?"),
 "d_ok": m("Your description already has the key details.", "आपके विवरण में मुख्य जानकारी पहले से है।", "మీ వివరణలో ముఖ్యమైన వివరాలు ఇప్పటికే ఉన్నాయి."),
 "d_ex": m("Example wording: {ex}", "उदाहरण: {ex}", "ఉదాహరణ: {ex}"),
 "d_txt": m("Your wording so far (max 150 characters): {txt}", "अब तक आपका विवरण (अधिकतम 150 अक्षर): {txt}", "ఇప్పటివరకు మీ వివరణ (గరిష్టం 150 అక్షరాలు): {txt}"),
 "d_cta": m("When you are ready, open the form and submit it yourself.", "तैयार होने पर फ़ॉर्म खोलकर खुद जमा करें।", "సిద్ధమైనప్పుడు ఫారమ్ తెరిచి మీరే సమర్పించండి."),
 "how_kw": m("keyword match", "कीवर्ड मिलान", "కీవర్డ్ సరిపోలిక"),
 "how_ai": m("AI semantic match", "AI अर्थ-आधारित मिलान", "AI అర్థ ఆధారిత సరిపోలిక"),
}

LBL = {"report": m("Report an Issue", "समस्या दर्ज करें", "సమస్యను నమోదు చేయండి"),
       "login": m("Citizen login", "नागरिक लॉगिन", "పౌరుల లాగిన్"),
       "tracker": m("Public tracker", "सार्वजनिक ट्रैकर", "పబ్లిక్ ట్రాకర్"),
       "track": m("Track Complaint", "शिकायत ट्रैक करें", "ఫిర్యాదును ట్రాక్ చేయండి"),
       "cats": m("Complaint Categories", "शिकायत श्रेणियाँ", "ఫిర్యాదు వర్గాలు"),
       "prio": m("Priority Explanation", "प्राथमिकता की व्याख्या", "ప్రాధాన్యత వివరణ"),
       "faq": m("FAQs", "सामान्य प्रश्न", "తరచుగా అడిగే ప్రశ్నలు")}

STAT = {"SUBMITTED": m("Submitted", "दर्ज", "సమర్పించబడింది"),
        "DISPATCHED": m("Dispatched", "दल भेजा गया", "బృందం పంపబడింది"),
        "IN_PROGRESS": m("In progress", "काम जारी है", "పని జరుగుతోంది"),
        "COMPLETED": m("Completed", "पूर्ण", "పూర్తయింది")}

LVL = {"LOW": m("Low", "कम", "తక్కువ"),
       "MEDIUM": m("Medium", "मध्यम", "మధ్యస్థం"),
       "HIGH": m("High", "उच्च", "అధికం"),
       "CRITICAL": m("Critical", "अति गंभीर", "అత్యవసరం")}

SLA = {"ok": m("{span} left of the {n}-day target", "{n} दिन के लक्ष्य में {span} शेष", "{n} రోజుల లక్ష్యంలో {span} మిగిలి ఉంది"),
       "overdue": m("overdue by {span}", "{span} से विलंबित", "{span} ఆలస్యం"),
       "met": m("completed within the target", "लक्ष्य के भीतर पूर्ण", "లక్ష్యంలోపు పూర్తయింది"),
       "late": m("completed after the target", "लक्ष्य के बाद पूर्ण", "లక్ష్యం తర్వాత పూర్తయింది")}

G = lambda d, l: d.get(l) or d["en"]

INTENTS = [
 ("submit_for_me", r"(submit|file|raise|register|report) (it |this |that )?for me|you (submit|file|raise)|mere liye (darj|submit)|मेरे लिए दर्ज|నా తరపున"),
 ("duplicate", r"duplicate|same (issue|complaint|problem)|already (reported|complained)|merged|linked|डुप्लिकेट|पहले से|दोहराव|డూప్లికేట్|ఇప్పటికే"),
 ("priority", r"priorit|urgent|scored|ranked|why .*(high|critical|low)|ప్రాధాన్య|प्राथमिकता|ప్రియారిటీ"),
 ("categories", r"categor|types? of (issues|complaints|problems)|what (can|issues can) i report|श्रेणी|क्या शिकायत|ఏ రకమైన|వర్గాలు|ఏ సమస్యలు"),
 ("howto", r"how (do|to|can) i (report|submit|file|raise|complain)|how to (report|submit|file|complain)|report (an )?issue|file a complaint|complaint (ela|kaise)|shikayat kaise|शिकायत कैसे|कैसे दर्ज|ఎలా ఫిర్యాదు|ఫిర్యాదు ఎలా|ఎలా నమోదు"),
 ("status", r"status|track|progress|what happened|where is my|sthiti|kya hua|kya haal|emaindi|స్థితి|స్టేటస్|स्थिति|स्टेटस|ఏమైంది|ఎంత వరకు"),
 ("greet", r"^\s*(hi|hello|hey|help|menu|namaste|namaskaram|నమస్తే|నమస్కారం|नमस्ते|मदद|సహాయం)\b"),
]

ACTIONS = {"track": "status", "report": "howto", "categories": "categories", "priority": "priority", "faq": "faq", "hello": "greet"}

def _intent(msg):
    for name, pat in INTENTS:
        if re.search(pat, msg, re.I): return name
    return None

def _how(method): return G(MSG["how_ai"] if method == "bge-m3" else MSG["how_kw"], "en")
WHERE = re.compile(r"near|opposite|beside|behind|colony|street|road no|house|nagar|veedhi|lane|junction|కాలనీ|వీధి|దగ్గర|मोहल्ला|गली|के पास|कॉलोनी|daggara|paas|ke paas", re.I)
DANGER = re.compile(r"huge|large|big|small|deep|wide|danger|accident|school|hospital|main road|vehicle|children|pedda|chinna|bahut|bada|పెద్ద|చిన్న|ప్రమాద|बड़ा|बहुत|खतरा|स्कूल", re.I)

def _draft(draft, lang):
    r = text_service.classify(draft); parts = []
    if r["category"] == OTHER:
        parts.append(G(MSG["d_unsure"], lang))
    else:
        parts.append(G(MSG["d_cat"], lang).format(cat=r["category"], how=_how(r["method"]), score=round(r["score"] * 100)))
    miss = ([("q_where")] if not WHERE.search(draft) else []) + ([("q_since")] if duration_days(draft) is None else []) + ([("q_how")] if not DANGER.search(draft) and severity(draft) == "MEDIUM" else [])
    if miss and r["category"] != OTHER: parts.append(G(MSG["d_intro"], lang) + "\n- " + "\n- ".join(G(MSG[k], lang) for k in miss))
    elif r["category"] != OTHER: parts.append(G(MSG["d_ok"], lang))
    cd = next((c for c in CATEGORY_DEFS if c["name"] == r["category"]), None)
    if cd: ex = cd["examples"]; parts.append(G(MSG["d_ex"], lang).format(ex=ex[{"en": 0, "te": 2, "hi": 3}[lang]] if len(ex) > 3 else ex[0]))
    parts.append(G(MSG["d_txt"], lang).format(txt=draft.strip()[:150]))
    parts.append(G(MSG["d_cta"], lang))
    return "\n".join(parts)

def _status_reply(info, lang, role):
    if not isinstance(info, dict):
        return G(MSG["denied"], lang)
    sla_info = info.get("sla", ("ok", "0 days", 7))
    sla_state = sla_info[0] if isinstance(sla_info, (list, tuple)) and len(sla_info) > 0 else "ok"
    # Map unknown SLA state safely
    if sla_state not in SLA:
        sla_state = "ok"
    span = sla_info[1] if isinstance(sla_info, (list, tuple)) and len(sla_info) > 1 else "0 days"
    n = sla_info[2] if isinstance(sla_info, (list, tuple)) and len(sla_info) > 2 else 7
    lvl_key = info.get("level") or "LOW"
    lvl = G(LVL.get(lvl_key, LVL["LOW"]), lang)
    
    status_key = info.get("status", "SUBMITTED")
    status_str = G(STAT.get(status_key, STAT["SUBMITTED"]), lang)
    
    out = [G(MSG["status"], lang).format(ref=info.get("ref", "N/A"), cat=info.get("category", "General"), status=status_str, date=info.get("submitted", ""),
                                         crew=G(MSG["crew_y" if info.get("crew") else "crew_n"], lang), sla=G(SLA[sla_state], lang).format(span=span, n=n))]
    ai_lvl_key = info.get("ai_level") or lvl_key
    ai_lvl_str = G(LVL.get(ai_lvl_key, LVL["LOW"]), lang)
    man = G(MSG["manual"], lang).format(ai=ai_lvl_str) if info.get("manual") and info.get("ai_level") else ""
    if role in ("ADMIN", "WORKER", "COMMISSIONER"):
        out.append(G(MSG["prio"], lang).format(lvl=lvl, manual=man, expl=info.get("expl", "")))
        out.append(G(MSG["count"], lang).format(n=info.get("n", 1)))
    if info.get("linked"): out.append(G(MSG["linked"], lang))
    return "\n".join(out)


# ---------------- ROLE SPECIFIC HANDLERS ----------------

def _admin_assistant(msg, lang, action=None):
    """Admin Complaint Analysis Assistant handler."""
    t = msg.lower()
    if action == "prio_rules" or "priority" in t or "weight" in t or "score" in t or "formula" in t:
        return (
            "**AI Priority Calculation Engine (0-100 Score):**\n"
            "• **Base Severity (30 pts):** Low=4, Med=12, High=22, Critical=30.\n"
            "• **Safety Hazards (25 pts):** Sparking wires, open manholes, contamination (+25); school/hospital proximity (+16).\n"
            "• **Scale & Impact (20 pts):** Main road / junction / market (+16); colony (+10); prolonged duration (+4 to +10).\n"
            "• **Citizen Consensus (15 pts):** Linked citizen reports boost score (+5 per extra distinct user, max 15).\n"
            "• **SLA Age Escalation (10 pts):** Days pending relative to category target deadline (max 10).\n"
            "• *Critical Safety Floor:* Any verified critical safety hazard is bounded to a minimum score of 75 (CRITICAL)."
        ), [
            dict(label="Duplicate Rules", action="admin_dup"),
            dict(label="Cluster Advice", action="admin_cluster"),
            dict(label="Why Modal Guide", action="admin_why")
        ]
    if action == "admin_dup" or "duplicate" in t or "similarity" in t or "cluster" in t or "distance" in t:
        return (
            "**Duplicate Detection & Clustering Criteria:**\n"
            "• **Spatial Check:** Haversine distance. Distance ≤ 100m flags candidate duplicate. > 500m separates issues.\n"
            "• **Semantic Text Similarity:** BGE-M3 multilingual embeddings (cosine similarity) with lexical sequence matcher fallback.\n"
            "• **Confidence Formula:** 0.40 × Spatial + 0.20 × Category Match + 0.30 × Text Sim + 0.10 × Time Delta.\n"
            "• **Thresholds:** Conf ≥ 0.85 (Auto-linked on submit if same category & ≤100m). Conf 0.60–0.84 (Requires Admin manual confirmation under Duplicate Detection)."
        ), [
            dict(label="Priority Rules", action="prio_rules"),
            dict(label="Review Queue", href="/staff/duplicates")
        ]
    if action == "admin_cluster" or "split" in t or "merge" in t:
        return (
            "**Cluster Management Guidelines:**\n"
            "• When multiple reports refer to the same incident, they are grouped under a **Primary (Canon) Complaint**.\n"
            "• Dispatches and work progress update all linked citizens simultaneously.\n"
            "• If an inspection shows a linked report was actually a different issue, click **'Manage Cluster' → 'Split from Cluster'** to safely detach it as its own independent ticket."
        ), [
            dict(label="Priority Rules", action="prio_rules"),
            dict(label="Duplicate Queue", href="/staff/duplicates")
        ]
    if action == "admin_why" or "why" in t or "explanation" in t:
        return (
            "**Using the 'Why?' Priority Breakdown Modal:**\n"
            "• In the Complaint Queue, click the **'Why?' button** on any complaint row.\n"
            "• The modal displays: Base Severity, Safety Urgency, Duration Multiplier, Duplicate Boost, and Final Score.\n"
            "• If field circumstances require reassignment, use the **'Override' button** with a mandatory justification to log a transparent audit trail."
        ), [
            dict(label="Priority Rules", action="prio_rules"),
            dict(label="Complaint Queue", href="/staff")
        ]
    return (
        "**Complaint Analysis Assistant (Admin Portal)**\n"
        "I can help you review AI priority calculations, analyze duplicate clusters, explain scoring factors, and assist with category adjustments. What would you like to inspect?"
    ), [
        dict(label="Priority Scoring Rules", action="prio_rules"),
        dict(label="Duplicate Detection Logic", action="admin_dup"),
        dict(label="Cluster Management", action="admin_cluster"),
        dict(label="Why Modal Guide", action="admin_why")
    ]


def _worker_assistant(msg, lang, action=None):
    """Field Work Assistant handler for workers."""
    t = msg.lower()
    if action == "sop_pothole" or "pothole" in t or "road" in t:
        return (
            "**Standard Operating Procedure — Pothole & Road Repair:**\n"
            "1. **Safety:** Place warning cones and reflective signs 30m prior to work zone.\n"
            "2. **Excavation & Cleanout:** Remove loose gravel, dust, and water to reach solid base.\n"
            "3. **Tack Coat:** Apply emulsion tack coat evenly to bottom and vertical edges.\n"
            "4. **Filling & Compaction:** Fill with hot/cold mix bitumen in 50mm layers; compact with plate compactor.\n"
            "5. **Resolution Evidence:** Take a clear photo of the finished compacted surface with a landmark visible."
        ), [
            dict(label="Drainage SOP", action="sop_drain"),
            dict(label="Safety Hazards", action="worker_safety"),
            dict(label="Photo Evidence Guide", action="worker_evidence")
        ]
    if action == "sop_drain" or "drain" in t or "sewage" in t or "manhole" in t:
        return (
            "**Standard Operating Procedure — Drainage & Sewage Overflow:**\n"
            "1. **Hazard Check:** Test for toxic gas (H2S/Methane) before opening enclosed chambers. NEVER enter an unventilated manhole.\n"
            "2. **De-silting:** Use suction jetting machine for sewer lines or mechanical desilting for open drains.\n"
            "3. **Obstruction Removal:** Remove plastic and construction debris blocking the culvert/screen.\n"
            "4. **Disinfection:** Spray lime powder / disinfectant along overflowed banks after clearance.\n"
            "5. **Evidence:** Capture photo of free-flowing water and cleared grates."
        ), [
            dict(label="Pothole SOP", action="sop_pothole"),
            dict(label="Safety Hazards", action="worker_safety")
        ]
    if action == "worker_safety" or "safety" in t or "electric" in t or "wire" in t or "ppe" in t:
        return (
            "**On-Site Safety & Hazard Protocols:**\n"
            "• **Live Electrical Hazards:** Stay 10 meters away from fallen wires or sparking transformers. Coordinate with Electricity Department (APCPDCL/DISCOM) for certified power shutoff before approach.\n"
            "• **Personal Protective Equipment (PPE):** Safety vest, steel-toe boots, rubber gloves, and helmet mandatory on all road and drainage sites.\n"
            "• **Traffic Management:** Never work with your back to traffic. Assign a lookout person on high-speed roads."
        ), [
            dict(label="Photo Evidence Guide", action="worker_evidence"),
            dict(label="Pothole SOP", action="sop_pothole")
        ]
    if action == "worker_evidence" or "evidence" in t or "photo" in t or "report" in t or "complete" in t:
        return (
            "**Resolution Reporting Guidelines:**\n"
            "• Ensure before/after photos are taken from the **same vantage point** with a fixed landmark (building, pole, tree) in frame.\n"
            "• Verify work quality before clicking **'Mark Completed'** in your tasks queue.\n"
            "• Keep SHA-256 integrity intact by uploading original uncompressed photos directly from your device."
        ), [
            dict(label="Safety Checklist", action="worker_safety"),
            dict(label="My Tasks", href="/staff")
        ]
    return (
        "**Field Work Assistant (Municipal Crews)**\n"
        "I provide inspection checklists, field safety protocols, and SOP guides for civic repairs. How can I assist your field task today?"
    ), [
        dict(label="Pothole SOP", action="sop_pothole"),
        dict(label="Drainage SOP", action="sop_drain"),
        dict(label="On-Site Safety & PPE", action="worker_safety"),
        dict(label="Resolution Evidence Guide", action="worker_evidence")
    ]


def _commissioner_assistant(msg, metrics_tool, action=None):
    """Commissioner Municipal Intelligence Assistant: safe natural language KPI queries."""
    m = metrics_tool() if callable(metrics_tool) else {}
    t = msg.lower()

    if action == "kpi_overview" or "overview" in t or "summary" in t or "kpi" in t or "stats" in t:
        return (
            f"**Municipal Performance Overview:**\n"
            f"• **Total Citizen Reports:** {m.get('total', 0)} ({m.get('dups', 0)} merged duplicates)\n"
            f"• **Unique Civic Incidents:** {m.get('unique', 0)}\n"
            f"• **Open / In Progress:** {m.get('open', 0)} issues ({m.get('unassigned', 0)} unassigned)\n"
            f"• **Completed:** {m.get('done', 0)} issues\n"
            f"• **SLA Target Compliance:** {m.get('sla_pct', 100)}% met within {m.get('sla_days', 7)}-day target\n"
            f"• **High / Critical Urgency:** {m.get('critical', 0)} open issues requiring attention."
        ), [
            dict(label="SLA Compliance", action="kpi_sla"),
            dict(label="Ward Hotspots", action="kpi_wards"),
            dict(label="Critical Urgency", action="kpi_crit"),
            dict(label="Dashboard", href="/commissioner")
        ]
    if action == "kpi_sla" or "sla" in t or "overdue" in t or "delay" in t or "deadline" in t:
        return (
            f"**SLA Compliance & Turnaround Intelligence:**\n"
            f"• **Overall SLA Rate:** {m.get('sla_pct', 100)}% of closed cases resolved within municipal deadline.\n"
            f"• **Standard Target:** {m.get('sla_days', 7)} business days (Urgent issues: 1–3 days).\n"
            f"• Automated escalation multipliers dynamically raise priority points for every day pending past SLA."
        ), [
            dict(label="Overview KPIs", action="kpi_overview"),
            dict(label="Critical Issues", action="kpi_crit")
        ]
    if action == "kpi_wards" or "ward" in t or "hotspot" in t or "locality" in t or "area" in t or "location" in t:
        wards_str = "\n".join(f"• **{w}:** {c} issues" for w, c in m.get("top_wards", [])) or "No geographical clusters recorded."
        return (
            f"**Geographical Distribution & Ward Hotspots:**\n"
            f"{wards_str}\n\n"
            f"Geographic proximity clustering links incoming complaints within 100m to eliminate redundant crew dispatches."
        ), [
            dict(label="Overview KPIs", action="kpi_overview"),
            dict(label="Category Trends", action="kpi_cats")
        ]
    if action == "kpi_cats" or "category" in t or "categories" in t or "types" in t or "most" in t:
        cats_str = "\n".join(f"• **{c}:** {cnt} complaints" for c, cnt in m.get("top_cats", [])) or "No category data available."
        return (
            f"**Top Complaint Categories Across Municipality:**\n"
            f"{cats_str}\n\n"
            f"All citizen submissions are automatically categorized via multilingual embeddings upon intake."
        ), [
            dict(label="Overview KPIs", action="kpi_overview"),
            dict(label="Ward Hotspots", action="kpi_wards")
        ]
    if action == "kpi_crit" or "critical" in t or "urgent" in t or "hazard" in t or "emergency" in t:
        return (
            f"**Critical Public Safety Issues:**\n"
            f"• Currently **{m.get('critical', 0)} open high/critical** issues.\n"
            f"• Any issue detected with electrical hazard, open manhole, water contamination, or school vicinity is given an urgent-safety priority floor (≥75 pts).\n"
            f"• Commissioners can review and apply manual overrides with mandatory reason logging from the dashboard."
        ), [
            dict(label="Overview KPIs", action="kpi_overview"),
            dict(label="Open Work Queue", href="/commissioner")
        ]
    return (
        "**Municipal Intelligence Assistant (Commissioner Office)**\n"
        "I provide safe natural language querying against live municipal databases and grievance KPIs. What metric would you like to review?"
    ), [
        dict(label="Overview KPIs", action="kpi_overview"),
        dict(label="SLA Compliance", action="kpi_sla"),
        dict(label="Ward Hotspots", action="kpi_wards"),
        dict(label="Critical Urgency", action="kpi_crit"),
        dict(label="Complaint Categories", action="kpi_cats")
    ]


def respond(message, ctx, who, status_tool, hint="en", action=None, metrics_tool=None):
    """Unified entrypoint for all 4 role-specific AI assistants.
    who: None or dict with 'role': 'CITIZEN' | 'ADMIN' | 'WORKER' | 'COMMISSIONER'
    """
    ctx = dict(ctx or {})
    msg = (message or "").strip()[:500]
    role = (who or {}).get("role")

    # 1. Admin Assistant
    if role == "ADMIN":
        if action and action in ACTIONS:
            # Let general actions like priority or faq work
            pass
        elif action or any(k in msg.lower() for k in ("rule", "prio", "dup", "cluster", "why", "admin", "weight", "score", "inspect")):
            reply, btns = _admin_assistant(msg, hint, action=action)
            return dict(reply=reply, lang="en", style="admin", intent="admin_analysis", buttons=btns), ctx

    # 2. Worker Assistant
    if role == "WORKER":
        if action and action in ACTIONS:
            pass
        elif action or any(k in msg.lower() for k in ("sop", "pothole", "drain", "safe", "ppe", "photo", "evidence", "step", "field")):
            reply, btns = _worker_assistant(msg, hint, action=action)
            return dict(reply=reply, lang="en", style="worker", intent="worker_sop", buttons=btns), ctx

    # 3. Commissioner Assistant
    if role == "COMMISSIONER":
        if action and action in ACTIONS:
            pass
        elif action or any(k in msg.lower() for k in ("kpi", "sla", "ward", "hotspot", "metric", "count", "stat", "overview", "rate", "crit", "open", "done")):
            reply, btns = _commissioner_assistant(msg, metrics_tool, action=action)
            return dict(reply=reply, lang="en", style="commissioner", intent="municipal_intelligence", buttons=btns), ctx

    # 4. Citizen / General / Status fallback
    if action:
        intent = ACTIONS.get(action, "greet")
        lang = hint if hint in ("en", "hi", "te") else "en"
        style = "ui"
    else:
        lang, style = detect(msg)
        if style == "neutral":
            lang = ctx.get("lang") or hint if (ctx.get("lang") or hint) in ("en", "hi", "te") else "en"
        intent = "status" if REF.search(msg) else "bad_ref" if LOOSE.search(msg) else "personal" if personal(msg) else _intent(msg)

    ctx["lang"] = lang
    btns = []
    reply = None
    qa = [dict(label=G(LBL[k], lang), action=a) for k, a in (("track", "track"), ("report", "report"), ("cats", "categories"), ("prio", "priority"), ("faq", "faq"))]

    if intent == "status":
        ref = (REF.search(msg).group(0).upper() if REF.search(msg) else None)
        if not ref:
            reply = G(MSG["need_ref"], lang)
        else:
            info = status_tool(ref) if callable(status_tool) else "invalid"
            if info == "anon":
                reply, btns = G(MSG["anon"], lang), [dict(label=G(LBL["login"], lang), href="/login"), dict(label=G(LBL["tracker"], lang), href="/track?ref=" + ref)]
            elif info in ("denied", "invalid"):
                reply = G(MSG["denied"], lang)
            else:
                reply = _status_reply(info, lang, role)
        ctx["draft"] = None
    elif intent == "bad_ref":
        reply = G(MSG["bad_ref"], lang)
    elif intent == "personal":
        reply = G(MSG["personal"], lang)
    elif intent == "greet":
        if role == "ADMIN":
            reply, btns = _admin_assistant("hello", lang)
        elif role == "WORKER":
            reply, btns = _worker_assistant("hello", lang)
        elif role == "COMMISSIONER":
            reply, btns = _commissioner_assistant("hello", metrics_tool)
        else:
            reply, btns = G(MSG["greet"], lang), qa
    elif intent == "howto":
        reply, btns = G(MSG["howto"], lang), [dict(label=G(LBL["report"], lang), href="/citizen?p=new")]
        ctx["draft"] = None
    elif intent == "submit_for_me":
        reply, btns = G(MSG["nosub"], lang), [dict(label=G(LBL["report"], lang), href="/citizen?p=new")]
    elif intent == "categories":
        reply = G(MSG["cats"], lang)
        ctx["draft"] = None
    elif intent == "priority":
        reply = G(MSG["prio_help"], lang)
    elif intent == "duplicate":
        reply = G(MSG["dup_help"], lang)
    else:
        # Check if citizen is drafting an issue
        prior = ctx.get("draft")
        cand = (prior + " " + msg if prior else msg)[-400:]
        if text_service.classify(cand)["category"] != OTHER or prior:
            ctx["draft"] = cand
            reply, btns, intent = _draft(cand, lang), [dict(label=G(LBL["report"], lang), href="/citizen?p=new")], "draft"
        else:
            reply, btns, intent = G(MSG["fallback"], lang), qa, "fallback"

    return dict(reply=reply, lang=lang, style=style, intent=intent, buttons=btns), ctx
