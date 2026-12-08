"""Nagara Seva frontend templates and unified government design system.
Official Branding: Nagara Seva (Municipal Digital Services, Andhra Pradesh)
Color Palette:
- Deep Teal: #004D40
- Secondary Teal: #0B5A53
- Gold: #D4AF37
- Off-white: #F4F6F8
- Dark Slate: #1A252C
- Govt Login Soft Blue Gradient: #EBF3FA to #D8E7F5
"""

P = {
    "grid": "M3 3h7v7H3zM14 3h7v7h-7zM14 14h7v7h-7zM3 14h7v7H3z",
    "plus": "M12 5v14M5 12h14",
    "list": "M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01",
    "user": "M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2M12 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8",
    "out": "M9 21H5V3h4M16 17l5-5-5-5M21 12H9",
    "road": "M4 21L9 3M20 21L15 3M12 6v3M12 12v3M12 18v3",
    "drop": "M12 2s7 8 7 13a7 7 0 0 1-14 0c0-5 7-13 7-13z",
    "trash": "M3 6h18M8 6V4h8v2M6 6l1 15h10l1-15",
    "bulb": "M9 18h6M10 22h4M12 2a7 7 0 0 0-4 12c1 1 1 2 1 4h6c0-2 0-3 1-4a7 7 0 0 0-4-12z",
    "alert": "M12 9v4M12 17h.01M10.3 3.9L2 18a2 2 0 0 0 1.7 3h16.6A2 2 0 0 0 22 18L13.7 3.9a2 2 0 0 0-3.4 0z",
    "check": "M20 6L9 17l-5-5",
    "upload": "M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4M17 8l-5-5-5 5M12 3v12",
    "pin": "M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0zM12 7a3 3 0 1 0 0 6 3 3 0 0 0 0-6z",
    "eye": "M1 12s4-8 11-8 11 8 11 8-4 8-11 8S1 12 1 12zM12 9a3 3 0 1 0 0 6 3 3 0 0 0 0-6z",
    "users": "M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8M23 21v-2a4 4 0 0 0-3-3.9",
    "shield": "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z",
    "chat": "M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z",
    "chart": "M18 20V10M12 20V4M6 20v-6",
    "lock": "M19 11H5a2 2 0 0 0-2 2v7a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7a2 2 0 0 0-2-2zm-12 0V7a5 5 0 0 1 10 0v4",
    "settings": "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6z"
}

# Multilingual UI Dictionary (English, Telugu, Hindi)
T_LANG = {
    "en": {
        "brand": "Nagara Seva",
        "subtitle": "Municipal Digital Services, Andhra Pradesh",
        "Home": "Home",
        "About": "About",
        "Services": "Services",
        "How It Works": "How It Works",
        "Track Complaint": "Track Complaint",
        "Citizen Login": "Citizen Login",
        "Register": "Register",
        "Municipal Staff": "Municipal Staff",
        "Commissioner": "Commissioner",
        "Dashboard": "Dashboard",
        "Submit Complaint": "Submit Complaint",
        "My Complaints": "My Complaints",
        "Profile": "Profile",
        "My Profile": "My Profile",
        "Complaint Queue": "Complaint Queue",
        "Duplicate Detection": "Duplicate Detection",
        "My Tasks": "My Tasks",
        "Overview": "Overview",
        "Logout": "Log Out",
        "Total Complaints": "Total Complaints",
        "Submitted": "Submitted",
        "In Progress": "In Progress",
        "Resolved": "Resolved",
        "Completed": "Completed",
        "Awaiting Dispatch": "Awaiting Dispatch",
        "Dispatched / Active": "Dispatched / Active",
        "Unique Issues": "Unique Issues",
        "Recent Grievances": "Recent Grievances",
        "Recent Complaints": "Recent Complaints",
        "Reference": "Reference",
        "Description": "Description",
        "Location": "Location",
        "Status": "Status",
        "Action": "Action",
        "Actions": "Actions",
        "Date": "Date",
        "SLA Target": "SLA Target",
        "Pending": "Pending",
        "View Details": "View Details",
        "Submit New Complaint": "Submit New Complaint",
        "Report an Issue": "Report an Issue",
        "Change Password": "Change Password",
        "Preferences": "Preferences",
        "Save Preferences": "Save Preferences",
        "Display Theme": "Display Theme",
        "Preferred Language": "Preferred Language",
        "days": "days",
        "days from submission": "days from submission target",
        "Manage cluster": "Manage cluster"
    },
    "te": {
        "brand": "నగర సేవ",
        "subtitle": "మున్సిపల్ డిజిటల్ సేవలు, ఆంధ్రప్రదేశ్",
        "Home": "హోమ్",
        "About": "మా గురించి",
        "Services": "సేవలు",
        "How It Works": "ఎలా పనిచేస్తుంది",
        "Track Complaint": "ఫిర్యాదు ట్రాక్",
        "Citizen Login": "పౌరుల లాగిన్",
        "Register": "నమోదు",
        "Municipal Staff": "మున్సిపల్ సిబ్బంది",
        "Commissioner": "కమిషనర్",
        "Dashboard": "డాష్‌బోర్డ్",
        "Submit Complaint": "ఫిర్యాదు సమర్పించు",
        "My Complaints": "నా ఫిర్యాదులు",
        "Profile": "ప్రొఫైల్",
        "My Profile": "నా ప్రొఫైల్",
        "Complaint Queue": "ఫిర్యాదుల జాబితా",
        "Duplicate Detection": "డూప్లికేట్ గుర్తింపు",
        "My Tasks": "నా విధులు",
        "Overview": "అవలోకనం",
        "Logout": "లాగౌట్",
        "Total Complaints": "మొత్తం ఫిర్యాదులు",
        "Submitted": "సమర్పించబడింది",
        "In Progress": "పురోగతిలో ఉంది",
        "Resolved": "పరిష్కరించబడింది",
        "Completed": "పూర్తయింది",
        "Awaiting Dispatch": "కేటాయింపు కోసం వేచి ఉంది",
        "Dispatched / Active": "బృందం పనిలో ఉంది",
        "Unique Issues": "ప్రత్యేక సమస్యలు",
        "Recent Grievances": "ఇటీవలి ఫిర్యాదులు",
        "Recent Complaints": "ఇటీవలి ఫిర్యాదులు",
        "Reference": "రిఫరెన్స్",
        "Description": "వివరణ",
        "Location": "ప్రాంతం / చిరునామా",
        "Status": "స్థితి",
        "Action": "చర్య",
        "Actions": "చర్యలు",
        "Date": "తేదీ",
        "SLA Target": "లక్ష్య గడువు",
        "Pending": "పెండింగ్",
        "View Details": "వివరాలు చూడండి",
        "Submit New Complaint": "కొత్త ఫిర్యాదు చేయండి",
        "Report an Issue": "సమస్యను నివేదించండి",
        "Change Password": "పాస్‌వర్డ్ మార్చండి",
        "Preferences": "ప్రాధాన్యతలు",
        "Save Preferences": "భద్రపరచండి",
        "Display Theme": "డిస్‌ప్లే థీమ్",
        "Preferred Language": "ప్రాధాన్యత భాష",
        "days": "రోజులు",
        "days from submission": "రోజుల పరిష్కార లక్ష్యం",
        "Manage cluster": "క్లస్టర్ నిర్వహణ"
    },
    "hi": {
        "brand": "नगर सेवा",
        "subtitle": "नगर पालिका डिजिटल सेवाएं, आंध्र प्रदेश",
        "Home": "होम",
        "About": "हमारे बारे में",
        "Services": "सेवाएं",
        "How It Works": "यह कैसे काम करता है",
        "Track Complaint": "शिकायत ट्रैक करें",
        "Citizen Login": "नागरिक लॉगिन",
        "Register": "पंजीकरण",
        "Municipal Staff": "नगर पालिका कर्मचारी",
        "Commissioner": "कमिश्नर",
        "Dashboard": "डैशबोर्ड",
        "Submit Complaint": "शिकायत दर्ज करें",
        "My Complaints": "मेरी शिकायतें",
        "Profile": "प्रोफ़ाइल",
        "My Profile": "मेरी प्रोफ़ाइल",
        "Complaint Queue": "शिकायत कतार",
        "Duplicate Detection": "डुप्लिकेट पहचान",
        "My Tasks": "मेरे कार्य",
        "Overview": "अवलोकन",
        "Logout": "लॉगआउट",
        "Total Complaints": "कुल शिकायतें",
        "Submitted": "दर्ज",
        "In Progress": "प्रगति पर",
        "Resolved": "हल किया गया",
        "Completed": "पूर्ण",
        "Awaiting Dispatch": "प्रेषण की प्रतीक्षा",
        "Dispatched / Active": "दल भेजा गया / सक्रिय",
        "Unique Issues": "अद्वितीय समस्याएं",
        "Recent Grievances": "हाल की शिकायतें",
        "Recent Complaints": "हाल की शिकायतें",
        "Reference": "संदर्भ",
        "Description": "विवरण",
        "Location": "स्थान / पता",
        "Status": "स्थिति",
        "Action": "कार्रवाई",
        "Actions": "कार्रवाइयां",
        "Date": "दिनांक",
        "SLA Target": "लक्ष्य सीमा",
        "Pending": "लंबित",
        "View Details": "विवरण देखें",
        "Submit New Complaint": "नई शिकायत दर्ज करें",
        "Report an Issue": "समस्या दर्ज करें",
        "Change Password": "पासवर्ड बदलें",
        "Preferences": "प्राथमिकताएं",
        "Save Preferences": "सहेजें",
        "Display Theme": "थीम",
        "Preferred Language": "पसंदीदा भाषा",
        "days": "दिन",
        "days from submission": "दिनों की लक्ष्य सीमा",
        "Manage cluster": "क्लस्टर प्रबंधन"
    }
}

def tr(key, lang=None):
    """Dynamic translation helper."""
    if not lang:
        try:
            from flask import session
            lang = session.get("lang", "en") if session else "en"
        except Exception:
            lang = "en"
    l_dict = T_LANG.get(lang, T_LANG["en"])
    return l_dict.get(key) or T_LANG["en"].get(key) or key

CSS = """:root{
  --navy: #004D40;
  --navy-dark: #00332c;
  --sec-teal: #0B5A53;
  --saf: #D4AF37;
  --saf-light: #fff8e1;
  --saf-dark: #b89320;
  --green: #0B5A53;
  --bg: #F4F6F8;
  --ink: #1A252C;
  --mut: #5b6776;
  --line: #dde2e9;
  --card-bg: #ffffff;
  --side-bg: #ffffff;
  --top-bg: #004D40;
}
[data-theme="dark"]{
  --navy: #0B5A53;
  --navy-dark: #063833;
  --sec-teal: #004D40;
  --saf: #D4AF37;
  --saf-light: #2c2512;
  --saf-dark: #e6c34e;
  --green: #258451;
  --bg: #10171d;
  --ink: #e6ebf2;
  --mut: #94a3b8;
  --line: #223241;
  --card-bg: #16212b;
  --side-bg: #141e27;
  --top-bg: #091c18;
}
*{box-sizing:border-box}
body{margin:0;font-family:'Segoe UI',system-ui,-apple-system,sans-serif;background:var(--bg);color:var(--ink);font-size:14.5px;line-height:1.5;transition:background .2s,color .2s}
a{color:var(--navy)}[data-theme="dark"] a{color:#4db6ac}
.strip{height:4px;background:linear-gradient(90deg,var(--saf) 33%,#fff 33% 66%,var(--sec-teal) 66%)}
.top{background:var(--top-bg);color:#fff;display:flex;align-items:center;justify-content:space-between;padding:10px 24px;gap:16px;flex-wrap:wrap;border-bottom:1px solid rgba(212,175,55,.25);position:relative;z-index:100}
.brand{display:flex;align-items:center;gap:12px;color:#fff;text-decoration:none}
.brand svg.logo{width:40px;height:40px;flex-shrink:0}
.brand b{font-size:18.5px;display:block;line-height:1.1;letter-spacing:-.2px;color:#fff}.brand small{color:#cfd8dc;font-size:11px;letter-spacing:.3px}
.top nav{display:flex;gap:6px;flex-wrap:wrap;align-items:center}
.top nav a{color:#e0f2f1;text-decoration:none;padding:7px 12px;border-radius:6px;font-size:13.5px;font-weight:500;transition:all .15s}
.top nav a:hover{background:rgba(255,255,255,.12);color:#fff}
.top nav a.cta{background:var(--saf);color:#1A252C;font-weight:700}.top nav a.cta:hover{background:var(--saf-dark);color:#fff}
.top nav a.ol{border:1px solid rgba(255,255,255,.4)}.top nav a.ol:hover{border-color:var(--saf);color:var(--saf)}
.lang-pills{display:inline-flex;background:rgba(0,0,0,.2);border:1px solid rgba(212,175,55,.4);border-radius:20px;padding:2px 4px;gap:3px;align-items:center}
.lang-pills a{color:#e0f2f1;text-decoration:none;font-size:11.5px;font-weight:600;padding:2px 7px;border-radius:12px;transition:all .15s}
.lang-pills a:hover,.lang-pills a.active{background:var(--saf);color:#1A252C}
.btn,button{background:var(--navy);color:#fff;border:0;border-radius:6px;padding:9px 16px;font:inherit;font-weight:600;cursor:pointer;text-decoration:none;display:inline-flex;gap:6px;align-items:center;transition:background .15s}
.btn:hover,button:hover{background:var(--navy-dark)}
.btn.saf,button.saf{background:var(--saf);color:#1A252C}.btn.saf:hover,button.saf:hover{background:var(--saf-dark);color:#fff}
.btn.gr,button.gr{background:var(--sec-teal);color:#fff}.btn.gr:hover,button.gr:hover{background:var(--navy)}
.btn.ol{background:transparent;color:var(--navy);border:1px solid var(--navy)}[data-theme="dark"] .btn.ol{color:#80cbc4;border-color:#80cbc4}
.btn.ol:hover{background:rgba(0,77,64,.08)}button.sm,.btn.sm{padding:5px 11px;font-size:13px}
.shell{display:grid;grid-template-columns:240px 1fr;min-height:calc(100vh - 66px)}
.side{background:var(--side-bg);border-right:1px solid var(--line);padding:18px 12px}
.side a,.side button{display:flex;gap:10px;align-items:center;padding:10px 14px;border-radius:6px;color:var(--ink);text-decoration:none;font-weight:500;width:100%;background:none;margin-bottom:3px;font-size:14px;transition:all .15s}
.side a:hover,.side button:hover{background:var(--bg)}
.side a.on{background:var(--navy);color:#fff;font-weight:600}[data-theme="dark"] .side a.on{background:var(--sec-teal)}
.side .who{padding:8px 14px 14px;border-bottom:1px solid var(--line);margin-bottom:12px}.side .who small{color:var(--mut);display:block;text-transform:uppercase;font-size:11px;letter-spacing:.5px;font-weight:600}
.main{padding:24px 28px;min-width:0}h1{font-size:23px;margin:0 0 4px;color:var(--navy)}[data-theme="dark"] h1{color:#80cbc4}
h2{font-size:17.5px;margin:0 0 12px;color:var(--navy)}[data-theme="dark"] h2{color:#80cbc4}.sub{color:var(--mut);margin:0 0 20px}
.card{background:var(--card-bg);border:1px solid var(--line);border-radius:9px;padding:20px;margin-bottom:20px;box-shadow:0 1px 3px rgba(0,0,0,.05)}
.card.hd{padding:0}.card .ch{padding:14px 20px;border-bottom:1px solid var(--line);font-weight:600;color:var(--navy);display:flex;gap:8px;align-items:center}[data-theme="dark"] .card .ch{color:#80cbc4}.card .cb{padding:20px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-bottom:20px}
.stat{background:var(--card-bg);border:1px solid var(--line);border-left:4px solid var(--navy);border-radius:8px;padding:14px 16px}
.stat b{font-size:26px;display:block;color:var(--navy)}[data-theme="dark"] .stat b{color:#80cbc4}
.stat span{color:var(--mut);font-size:12.5px;text-transform:uppercase;letter-spacing:.3px;font-weight:500}
.stat.s{border-left-color:var(--saf)}.stat.g{border-left-color:var(--sec-teal)}.stat.r{border-left-color:#b3261e}
table{width:100%;border-collapse:collapse}th{background:var(--bg);color:var(--mut);font-size:11.5px;text-transform:uppercase;letter-spacing:.05em;text-align:left;padding:10px 12px;border-bottom:1px solid var(--line)}td{padding:12px;border-bottom:1px solid var(--line);vertical-align:top}tr:hover td{background:rgba(0,77,64,.02)}
.tw{overflow-x:auto}.bd{display:inline-block;padding:3px 10px;border-radius:12px;font-size:11.5px;font-weight:700;white-space:nowrap;letter-spacing:.2px}
.SUBMITTED{background:#e0f2f1;color:#004D40}.LOW{background:#e8f5e9;color:#2e7d32}.DISPATCHED,.HIGH{background:#fff8e1;color:#8d6e00}.IN_PROGRESS,.MEDIUM{background:#e0f7fa;color:#006064}.COMPLETED{background:#e8f5e9;color:#0B5A53}.CRITICAL{background:#ffebee;color:#c62828}
.bd.VERIFIED{background:#e8f5e9;color:#1b5e20;border:1px solid #a5d6a7}.bd.MODIFIED{background:#ffebee;color:#b71c1c;border:1px solid #ef9a9a}.bd.MISSING,.bd.UNVERIFIED{background:#fff8e1;color:#f57f17;border:1px solid #ffe082}
button.warn,.btn.warn{background:#d97706;color:#fff}
label{font-weight:600;font-size:13.5px;display:block;margin:0 0 5px}input,select,textarea{width:100%;padding:10px 12px;border:1px solid var(--line);border-radius:6px;font:inherit;background:var(--card-bg);color:var(--ink)}
input:focus,select:focus,textarea:focus{outline:2px solid rgba(212,175,55,.4);border-color:var(--saf)}
input[type=checkbox]{width:auto}.fld{margin-bottom:16px}.hint{color:var(--mut);font-size:12.5px}.cnt{float:right;color:var(--mut);font-weight:400}
.msg{background:var(--saf-light);border:1px solid var(--saf);color:#4a3800;border-radius:6px;padding:12px 16px;margin-bottom:18px;font-weight:500}[data-theme="dark"] .msg{background:#2a230e;color:#ffe082}
.pw{position:relative}.pw button{position:absolute;right:4px;top:4px;background:none;color:var(--navy);padding:6px 10px;font-size:12px}[data-theme="dark"] .pw button{color:#80cbc4}
.drop{border:2px dashed #90a4ae;border-radius:8px;padding:26px;text-align:center;background:var(--bg);cursor:pointer;transition:all .2s}.drop.on{border-color:var(--saf);background:var(--saf-light)}.drop img,.drop video{max-width:100%;max-height:220px;border-radius:6px;margin-top:10px}
.sec{display:flex;gap:10px;align-items:center}.sec i{background:var(--navy);color:#fff;border-radius:50%;width:24px;height:24px;display:grid;place-items:center;font-style:normal;font-size:12px}
.tl{display:flex;margin:8px 0}.tl div{flex:1;text-align:center;position:relative;font-size:12.5px;color:var(--mut)}.tl div:before{content:'';position:absolute;top:13px;left:-50%;width:100%;height:3px;background:var(--line)}.tl div:first-child:before{display:none}
.tl span{position:relative;z-index:1;display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:var(--card-bg);border:2px solid var(--line);margin:0 auto 5px}.tl .d span{background:var(--sec-teal);border-color:var(--sec-teal);color:#fff}.tl .d:before{background:var(--sec-teal)}.tl .c span{background:var(--saf);border-color:var(--saf);color:#1A252C}.tl .d,.tl .c{color:var(--ink);font-weight:600}
.hero{background:linear-gradient(135deg,var(--navy) 0%,var(--sec-teal) 100%);color:#fff;padding:60px 24px 20px;position:relative;overflow:hidden}.hero .in{max-width:1120px;margin:auto;display:grid;grid-template-columns:1.2fr 1fr;gap:36px;align-items:center}.hero h1{color:#fff;font-size:38px;line-height:1.18;margin-bottom:14px;letter-spacing:-.5px}.hero p{color:#e0f2f1;font-size:16px;max-width:540px}.hero .acts{display:flex;gap:12px;margin:24px 0 20px;flex-wrap:wrap}
.wrap{max-width:1120px;margin:auto;padding:48px 24px}.g3{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:18px}.svc{background:var(--card-bg);border:1px solid var(--line);border-radius:8px;padding:20px;transition:transform .15s}.svc:hover{transform:translateY(-2px)}
.svc .ico{width:42px;height:42px;border-radius:7px;background:var(--saf-light);color:#8d6e00;display:grid;place-items:center;margin-bottom:12px}
.steps .n{width:36px;height:36px;border-radius:50%;background:var(--saf);color:#1A252C;display:grid;place-items:center;font-weight:800;margin-bottom:10px}.band{background:var(--card-bg);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
footer{background:var(--navy-dark);color:#b0bec5;padding:32px 24px;font-size:13px}footer .in{max-width:1120px;margin:auto;display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap}footer b{color:#fff}
.center{max-width:440px;margin:40px auto}.two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
/* Profile Dropdown */
.profile-menu{position:relative;display:inline-block}
.avatar-btn{background:none;border:none;padding:0;cursor:pointer;display:flex;align-items:center;gap:10px;color:#fff}
.avatar-circle{width:34px;height:34px;border-radius:50%;background:var(--saf);color:#1A252C;font-weight:800;font-size:13px;display:grid;place-items:center;border:2px solid rgba(255,255,255,.3)}
.profile-dropdown{display:none;position:absolute;right:0;top:100%;margin-top:8px;background:var(--card-bg);color:var(--ink);border:1px solid var(--line);border-radius:8px;width:240px;box-shadow:0 8px 24px rgba(0,0,0,.15);z-index:200;padding:8px 0}
.profile-menu:focus-within .profile-dropdown,.profile-menu:hover .profile-dropdown{display:block}
.profile-dropdown a,.profile-dropdown button{display:flex;align-items:center;gap:10px;padding:9px 16px;color:var(--ink);text-decoration:none;font-size:13.5px;width:100%;background:none;border:0;font-weight:500;text-align:left}
.profile-dropdown a:hover,.profile-dropdown button:hover{background:var(--bg)}
.profile-dropdown .divider{height:1px;background:var(--line);margin:6px 0}
.profile-dropdown .user-info{padding:10px 16px;border-bottom:1px solid var(--line)}
.profile-dropdown .user-info b{display:block;font-size:14px;color:var(--navy)}[data-theme="dark"] .profile-dropdown .user-info b{color:#80cbc4}
.profile-dropdown .user-info span{font-size:12px;color:var(--mut)}
/* Modal Styles */
.modal-overlay{display:none;position:fixed;inset:0;background:rgba(0,0,0,.5);z-index:999;place-items:center;padding:16px}
.modal-overlay.open{display:grid}
.modal-box{background:var(--card-bg);border:1px solid var(--line);border-radius:10px;max-width:620px;width:100%;padding:24px;max-height:90vh;overflow-y:auto;box-shadow:0 12px 36px rgba(0,0,0,.25)}
.modal-hdr{display:flex;justify-content:space-between;align-items:center;margin-bottom:16px;border-bottom:1px solid var(--line);padding-bottom:12px}
.modal-hdr h3{margin:0;color:var(--navy)}[data-theme="dark"] .modal-hdr h3{color:#80cbc4}
.modal-close{background:none;border:0;font-size:22px;color:var(--mut);cursor:pointer;padding:0 4px}
.prio-item{display:flex;justify-content:space-between;padding:10px 0;border-bottom:1px solid var(--line)}
.prio-bar{height:8px;background:var(--line);border-radius:4px;overflow:hidden;margin-top:6px}
.prio-bar-fill{height:100%;background:var(--saf)}
/* Floating Assistant Widget */
.chat-fab{position:fixed;bottom:24px;right:24px;background:var(--navy);color:#fff;border-radius:30px;padding:12px 20px;display:flex;gap:10px;align-items:center;box-shadow:0 6px 20px rgba(0,77,64,.35);cursor:pointer;z-index:500;border:2px solid var(--saf);font-weight:700;font-size:14px}
.chat-fab:hover{background:var(--sec-teal)}
.chat-window{display:none;position:fixed;bottom:84px;right:24px;width:370px;height:520px;background:var(--card-bg);border:1px solid var(--line);border-radius:12px;box-shadow:0 12px 40px rgba(0,0,0,.25);z-index:500;flex-direction:column;overflow:hidden}
.chat-window.open{display:flex}
.chat-top{background:var(--navy);color:#fff;padding:14px 16px;display:flex;justify-content:space-between;align-items:center}
.chat-top b{font-size:14px}.chat-top small{color:#cfd8dc;display:block;font-size:11px}
.chat-body{flex:1;padding:14px;overflow-y:auto;display:flex;flex-direction:column;gap:10px;font-size:13.5px}
.chat-msg{max-width:85%;padding:10px 14px;border-radius:8px;line-height:1.4}
.chat-msg.bot{background:var(--bg);color:var(--ink);align-self:flex-start;border:1px solid var(--line)}
.chat-msg.user{background:var(--navy);color:#fff;align-self:flex-end}
.chat-btns{display:flex;flex-wrap:wrap;gap:6px;margin-top:6px}
.chat-btns button,.chat-btns a{padding:5px 10px;font-size:12px;border-radius:14px;border:1px solid var(--saf);background:var(--saf-light);color:#6b5200;font-weight:600;text-decoration:none}
[data-theme="dark"] .chat-btns button,[data-theme="dark"] .chat-btns a{background:#2a230e;color:#ffe082}
.chat-foot{padding:10px;border-top:1px solid var(--line);display:flex;gap:6px}
.chat-foot input{flex:1;padding:8px 12px;font-size:13px}

/* Modern Government Portal Login Screen (Puramithra / CDMA AP Theme) */
.gov-auth-container{min-height:calc(100vh - 120px);display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#EBF3FA 0%,#D5E5F5 100%);padding:36px 16px}
[data-theme="dark"] .gov-auth-container{background:linear-gradient(135deg,#0c141c 0%,#13202d 100%)}
.gov-card{background:var(--card-bg);border:1px solid #c9dbe9;border-radius:14px;max-width:460px;width:100%;padding:32px 30px;box-shadow:0 12px 35px rgba(0,77,64,.12);position:relative;overflow:hidden}
[data-theme="dark"] .gov-card{border-color:#22364a;box-shadow:0 12px 35px rgba(0,0,0,.4)}
.gov-card::before{content:'';position:absolute;top:0;left:0;right:0;height:5px;background:linear-gradient(90deg,var(--saf) 0%,var(--navy) 50%,var(--sec-teal) 100%)}
.gov-card-top{text-align:center;margin-bottom:24px}
.gov-emblem-wrap{width:68px;height:68px;margin:0 auto 12px;display:grid;place-items:center;border-radius:50%;background:#fff;border:3px solid var(--saf);box-shadow:0 4px 12px rgba(212,175,55,.25)}
[data-theme="dark"] .gov-emblem-wrap{background:#16212b}
.gov-emblem-wrap svg{width:46px;height:46px}
.gov-state-title{font-size:11.5px;font-weight:800;letter-spacing:1px;color:var(--navy);text-transform:uppercase}
[data-theme="dark"] .gov-state-title{color:#80cbc4}
.gov-dept-title{font-size:12px;color:var(--mut);font-weight:500;margin:2px 0 6px}
.gov-portal-title{font-size:20px;font-weight:800;color:var(--navy);letter-spacing:-.3px}
[data-theme="dark"] .gov-portal-title{color:#80cbc4}
.gov-card-divider{height:1px;background:linear-gradient(90deg,transparent,#D4AF37,transparent);margin:14px auto;width:80%}
.gov-card-heading{font-size:16px;font-weight:700;color:var(--ink);margin:0 0 4px;text-transform:uppercase;letter-spacing:.5px}
.gov-card-sub{font-size:12.5px;color:var(--mut);margin:0}
.gov-input-group{margin-bottom:16px}
.gov-input-group label{font-size:13px;font-weight:600;color:var(--ink);margin-bottom:6px;display:flex;justify-content:space-between}
.gov-input-group input{padding:12px 14px;border:1.5px solid #cbd5e1;border-radius:8px;font-size:14px;background:#f8fafc;transition:all .15s}
[data-theme="dark"] .gov-input-group input{background:#1a2734;border-color:#2a3e52}
.gov-input-group input:focus{border-color:var(--navy);background:#fff;box-shadow:0 0 0 3px rgba(0,77,64,.15)}
[data-theme="dark"] .gov-input-group input:focus{background:#1a2734;border-color:#80cbc4;box-shadow:0 0 0 3px rgba(128,203,196,.2)}
.btn-gov-primary{width:100%;justify-content:center;padding:13px;font-size:15px;background:linear-gradient(135deg,var(--navy) 0%,var(--sec-teal) 100%);color:#fff;border-radius:8px;font-weight:700;border:0;box-shadow:0 4px 12px rgba(0,77,64,.25);cursor:pointer;transition:all .2s;text-transform:uppercase;letter-spacing:.4px}
.btn-gov-primary:hover{background:var(--navy-dark);box-shadow:0 6px 16px rgba(0,77,64,.35)}
.gov-card-tabs{display:flex;border:1px solid #cbd5e1;border-radius:8px;overflow:hidden;margin-bottom:20px}
.gov-card-tabs a{flex:1;text-align:center;padding:8px 6px;font-size:12px;font-weight:600;text-decoration:none;color:var(--mut);background:#f1f5f9;transition:all .15s}
[data-theme="dark"] .gov-card-tabs a{background:#1c2a38;color:#94a3b8}
.gov-card-tabs a.active{background:var(--navy);color:#fff}
[data-theme="dark"] .gov-card-tabs a.active{background:var(--sec-teal)}
.gov-card-footer{text-align:center;margin-top:20px;padding-top:16px;border-top:1px solid var(--line);font-size:12.5px;color:var(--mut)}
.gov-secure-badge{display:flex;align-items:center;justify-content:center;gap:6px;font-size:11.5px;color:var(--sec-teal);margin-top:10px;font-weight:600}
@media(max-width:820px){.shell{grid-template-columns:1fr}.side{display:flex;overflow-x:auto;border-right:0;border-bottom:1px solid var(--line)}.side .who{display:none}.side a,.side button{white-space:nowrap;width:auto}.hero .in{grid-template-columns:1fr}.hero h1{font-size:28px}.two{grid-template-columns:1fr}.main{padding:16px}.chat-window{width:calc(100vw - 32px);right:16px;bottom:76px}}"""

# Nagara Seva Official SVG Emblem Logo (Pillars + Municipal Dome + Gold border, strictly NO 'AI')
SVG_LOGO = """<svg class="logo" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Nagara Seva Logo">
  <circle cx="24" cy="24" r="22" fill="#004D40" stroke="#D4AF37" stroke-width="2.2"/>
  <!-- Classical Civic Municipal Building -->
  <path d="M12 21h24v2.5H12zm2 2.5h2.2v9h-2.2zm5.8 0h2.2v9h-2.2zm5.8 0h2.2v9h-2.2zm5.8 0h2.2v9h-2.2zm-13.6 9h20v2.5H10z" fill="#F4F6F8"/>
  <path d="M24 11l-14 10h28z" fill="#D4AF37"/>
  <!-- Municipal Emblem Chakra / Sun -->
  <circle cx="24" cy="16.5" r="2.2" fill="#004D40" stroke="#D4AF37" stroke-width="0.8"/>
  <circle cx="17" cy="37" r="1.5" fill="#D4AF37"/>
  <circle cx="24" cy="37" r="1.5" fill="#D4AF37"/>
  <circle cx="31" cy="37" r="1.5" fill="#D4AF37"/>
</svg>"""

M = """{% macro ic(n,s=18) %}<svg width={{s}} height={{s}} viewBox="0 0 24 24" fill=none stroke=currentColor stroke-width=2 stroke-linecap=round stroke-linejoin=round aria-hidden=true><path d="{{P[n]}}"/></svg>{% endmacro %}
{% macro pw(name,label) %}<div class=fld><label>{{label}}</label><div class=pw><input type=password name={{name}} required><button type=button onclick=eye(this) aria-label="Show or hide password">Show</button></div></div>{% endmacro %}
{% macro bd(s) %}<span class="bd {{s}}">{{s.replace('_',' ').title()}}</span>{% endmacro %}
{% macro tl(st) %}{% set i={'SUBMITTED':0,'DISPATCHED':2,'IN_PROGRESS':3,'COMPLETED':4}[st] %}<div class=tl>{% for n in ['Submitted','Reviewed','Dispatched','In Progress','Completed'] %}<div class="{{'d' if loop.index0<i or (i==4) else 'c' if loop.index0==i else ''}}"><span>{% if loop.index0<i or i==4 %}✓{% else %}{{loop.index}}{% endif %}</span>{{n}}</div>{% endfor %}</div>{% endmacro %}"""

BASE = """{% from 'm' import ic %}<!doctype html><html lang={{lang or 'en'}} data-theme="{{theme or 'light'}}"><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{{tr('brand')}} - {{tr('subtitle')}}</title><style>""" + CSS + """</style></head><body>
<div class=strip></div>
<div class=top>
  <a class=brand href=/>""" + SVG_LOGO + """<span><b>{{tr('brand')}}</b><small>{{tr('subtitle')}}</small></span></a>
  <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
    <!-- Dynamic Language Selector Pills -->
    <div class=lang-pills title="Change Language / భాషను మార్చండి / भाषा बदलें">
      <a href="/set-lang/en" class="{{'active' if (lang or 'en')=='en'}}">EN</a>
      <a href="/set-lang/te" class="{{'active' if lang=='te'}}">తెలుగు</a>
      <a href="/set-lang/hi" class="{{'active' if lang=='hi'}}">हिंदी</a>
    </div>
    {% if cu %}
    <div class=profile-menu>
      <button class=avatar-btn type=button>
        <div class=avatar-circle>{{initials}}</div>
        <div style="text-align:left">
          <b style="display:block;font-size:13.5px">{{cu.name}}</b>
          <small style="color:#b2dfdb;font-size:11px">{{cu.role.title()}}</small>
        </div>
        <svg width=14 height=14 viewBox="0 0 24 24" fill=none stroke=currentColor stroke-width=2><path d="M6 9l6 6 6-6"/></svg>
      </button>
      <div class=profile-dropdown>
        <div class=user-info>
          <b>{{cu.name}}</b>
          <span>{{cu.email}}</span>
        </div>
        <a href=/profile>{{ic('user',16)}} {{tr('My Profile')}}</a>
        <a href=/change-password>{{ic('lock',16)}} {{tr('Change Password')}}</a>
        <div class=divider></div>
        <form method=post action=/preferences style="padding:4px 16px">
          <input type=hidden name=_csrf value="{{csrf()}}">
          <div style="font-size:11px;font-weight:700;color:var(--mut);text-transform:uppercase;margin-bottom:6px">{{tr('Theme')}}</div>
          <div style="display:flex;gap:6px;margin-bottom:6px">
            <button name=theme value=light class="btn ol sm" style="padding:3px 8px;font-size:11px" type=submit>☀️ {{tr('Light')}}</button>
            <button name=theme value=dark class="btn ol sm" style="padding:3px 8px;font-size:11px" type=submit>🌙 {{tr('Dark')}}</button>
          </div>
        </form>
        <div class=divider></div>
        <form method=post action=/logout><input type=hidden name=_csrf value="{{csrf()}}"><button type=submit style="color:#c62828">{{ic('out',16)}} {{tr('Logout')}}</button></form>
      </div>
    </div>
    {% else %}
    <nav>
      <a href=/#top>{{tr('Home')}}</a><a href=/#about>{{tr('About')}}</a><a href=/#services>{{tr('Services')}}</a><a href=/#how>{{tr('How It Works')}}</a><a href=/track>{{tr('Track Complaint')}}</a>
      <a class=ol href=/login>{{tr('Citizen Login')}}</a><a class=cta href=/register>{{tr('Register')}}</a><a class=ol href=/staff/login>{{tr('Municipal Staff')}}</a><a class=ol href=/commissioner/login>{{tr('Commissioner')}}</a>
    </nav>
    {% endif %}
  </div>
</div>

{% if cu %}
<div class=shell>
  <aside class=side>
    <div class=who><b>{{cu.name}}</b><small>{{cu.role.title()}} Portal</small></div>
    {% set cur=request.full_path.rstrip('?') %}
    {% for t,h,i in nav %}
      <a href="{{h}}" class="{{'on' if h==cur}}">{{ic(i)}}{{tr(t)}}</a>
    {% endfor %}
    <form method=post action=/logout><input type=hidden name=_csrf value="{{csrf()}}"><button type=submit>{{ic('out')}}{{tr('Logout')}}</button></form>
  </aside>
  <div class=main>
    {% for m in get_flashed_messages() %}<div class=msg>{{m}}</div>{% endfor %}
    {% block body %}{% endblock %}
  </div>
</div>
{% else %}
  {% for m in get_flashed_messages() %}<div class=wrap style="padding:14px 24px 0"><div class=msg>{{m}}</div></div>{% endfor %}
  {% block pub %}{% endblock %}
{% endif %}

<!-- Floating Role-Specific Assistant Widget -->
<div class=chat-fab onclick="toggleChat()">
  {{ic('chat',18)}} <span>{{assistant_title or tr('brand') + ' ' + tr('Services')}}</span>
</div>
<div class=chat-window id=chatWin>
  <div class=chat-top>
    <div>
      <b>{{assistant_title or 'Nagara Seva Assistant'}}</b>
      <small>Telugu / Hindi / English Grievance Support</small>
    </div>
    <button class=modal-close style="color:#fff" onclick="toggleChat()">✕</button>
  </div>
  <div class=chat-body id=chatBody>
    <div class="chat-msg bot">
      {% if cu and cu.role=='ADMIN' %}
        Hello Administrator. I am your Complaint Analysis Assistant. Ask me about priority weights, duplicate clustering rules, or cluster splitting.
      {% elif cu and cu.role=='WORKER' %}
        Hello Field Worker. I am your Field Work Assistant. Ask for pothole SOPs, drainage checklists, safety PPE protocols, or evidence reporting rules.
      {% elif cu and cu.role=='COMMISSIONER' %}
        Welcome Commissioner. I am your Municipal Intelligence Assistant. Ask natural language questions regarding live KPIs, ward hotspots, or SLA compliance.
      {% else %}
        Hello! I am your Nagara Seva assistant. I can help you report an issue, track your complaint (e.g. CIV-2026-000001), or assist in Telugu, Hindi and English.
      {% endif %}
    </div>
  </div>
  <div class=chat-foot>
    <input id=chatIn placeholder="Type a question or complaint ref..." onkeydown="if(event.key==='Enter')sendChat()">
    <button class="btn sm saf" onclick="sendChat()">Send</button>
  </div>
</div>

<script>
function eye(b){const i=b.parentNode.querySelector('input');i.type=i.type==='password'?'text':'password';b.textContent=i.type==='password'?'Show':'Hide'}
function toggleChat(){const w=document.getElementById('chatWin');w.classList.toggle('open');if(w.classList.contains('open'))document.getElementById('chatIn').focus()}
async function sendChat(customMsg,action){
  const inp=document.getElementById('chatIn');
  const msg=customMsg||inp.value.trim();
  if(!msg&&!action)return;
  const b=document.getElementById('chatBody');
  if(msg){
    const u=document.createElement('div');u.className='chat-msg user';u.textContent=msg;b.appendChild(u);
    inp.value='';
  }
  b.scrollTop=b.scrollHeight;
  try{
    const r=await fetch('/api/chatbot',{method:'POST',headers:{'Content-Type':'application/json','X-CSRF-Token':'{{csrf()}}'},body:JSON.stringify({message:msg,action:action})});
    const d=await r.json();
    const bot=document.createElement('div');bot.className='chat-msg bot';
    bot.innerHTML=d.reply.replace(/\\n/g,'<br>').replace(/\\*\\*(.*?)\\*\\*/g,'<b>$1</b>').replace(/•/g,'&bull;');
    if(d.buttons&&d.buttons.length){
      const btns=document.createElement('div');btns.className='chat-btns';
      d.buttons.forEach(x=>{
        if(x.href){
          const a=document.createElement('a');a.href=x.href;a.textContent=x.label;btns.appendChild(a);
        } else {
          const btn=document.createElement('button');btn.type='button';btn.textContent=x.label;btn.onclick=()=>sendChat('',x.action);btns.appendChild(btn);
        }
      });
      bot.appendChild(btns);
    }
    b.appendChild(bot);
  }catch(e){
    const err=document.createElement('div');err.className='chat-msg bot';err.textContent='Assistant temporarily unavailable. Please retry.';b.appendChild(err);
  }
  b.scrollTop=b.scrollHeight;
}
</script>
</body></html>"""

def head(t, s=""):
    return "<h1>%s</h1><p class=sub>%s</p>" % (t, s)

T = {
    "m": M,
    "base": BASE,
    "index": """{% extends 'base' %}{% from 'm' import ic %}{% block pub %}
<section class=hero id=top>
  <div class=in>
    <div>
      <h1>{{tr('brand')}}</h1>
      <p style="font-size:18px;font-weight:600;color:var(--saf);margin-top:-6px;margin-bottom:12px">{{tr('subtitle')}}</p>
      <p>Report potholes, drainage overflow, garbage accumulation, water supply leaks and streetlight faults with photo or video evidence. Our smart municipal platform eliminates duplicate crew dispatches and tracks every issue to verified completion.</p>
      <div class=acts>
        {% if cu and cu.role=='CITIZEN' %}
          <a class="btn saf" href="/citizen?p=new">{{tr('Report an Issue')}}</a>
          <a class="btn ol" href="/citizen?p=list" style="color:#fff;border-color:#fff">{{tr('My Complaints')}}</a>
        {% elif cu and cu.role in ('ADMIN','WORKER') %}
          <a class="btn saf" href="/staff">{{tr('My Tasks')}}</a>
        {% elif cu and cu.role=='COMMISSIONER' %}
          <a class="btn saf" href="/commissioner">{{tr('Overview')}}</a>
        {% else %}
          <a class="btn saf" href="/login">{{tr('Report an Issue')}}</a>
          <a class="btn ol" href="/track" style="color:#fff;border-color:#fff">{{tr('Track Complaint')}}</a>
        {% endif %}
      </div>
      <!-- Direct Public Tracker -->
      <form action=/track method=get style="max-width:440px;margin-top:16px;display:flex;gap:6px">
        <input name=ref placeholder="Enter reference number (e.g. CIV-2026-000001)" style="border-radius:6px;background:#fff;color:#1A252C" required>
        <button class="btn saf" type=submit style="white-space:nowrap">{{tr('Search') or 'Track'}}</button>
      </form>
    </div>
    <svg viewBox="0 0 400 220" role=img aria-label="Nagara Seva Skyline">
      <defs>
        <linearGradient id="skyGrad" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#0B5A53"/><stop offset="100%" stop-color="#004D40"/></linearGradient>
      </defs>
      <rect width="400" height="220" fill="url(#skyGrad)"/>
      <g fill="#063833">
        <rect x=10 y=100 width=50 height=120 />
        <rect x=65 y=60 width=55 height=160 />
        <rect x=125 y=120 width=45 height=100 />
        <rect x=175 y=40 width=60 height=180 />
        <rect x=240 y=85 width=50 height=135 />
        <rect x=295 y=65 width=55 height=155 />
        <rect x=355 y=110 width=40 height=110 />
      </g>
      <!-- Building Windows -->
      <g fill="#D4AF37">
        <rect x=78 y=75 width=8 height=8 /><rect x=95 y=75 width=8 height=8 />
        <rect x=188 y=58 width=8 height=8 /><rect x=206 y=58 width=8 height=8 />
        <rect x=188 y=80 width=8 height=8 /><rect x=308 y=80 width=8 height=8 />
        <rect x=325 y=80 width=8 height=8 />
      </g>
      <circle cx="82" cy="75" r="4" fill="#D4AF37"/>
      <circle cx="188" cy="58" r="5" fill="#D4AF37"/>
      <circle cx="308" cy="80" r="4" fill="#D4AF37"/>
      <rect x=0 y=216 width=400 height=4 fill="#D4AF37" />
    </svg>
  </div>
</section>

<section class=band>
  <div class=wrap style="padding:28px 24px">
    <div class=stats style="margin:0">
      <div class=stat><b>{{st.reports}}</b><span>{{tr('Total Complaints')}}</span></div>
      <div class="stat s"><b>{{st.unique}}</b><span>{{tr('Unique Issues')}}</span></div>
      <div class="stat g"><b>{{st.done}}</b><span>{{tr('Resolved')}}</span></div>
      <div class=stat><b>{{st.pct}}%</b><span>Resolution Rate</span></div>
    </div>
  </div>
</section>

<section class=wrap id=about>
  <h2>About Nagara Seva</h2>
  <p style="max-width:780px">Nagara Seva is the unified municipal grievance redressal and public work monitoring platform for Andhra Pradesh. Designed to empower citizens and streamline municipal crew dispatches, Nagara Seva connects residents directly with civic administration for roads, water supply, drainage, garbage, and public safety.</p>
</section>

<section class=band id=services>
  <div class=wrap>
    <h2>{{tr('Services')}}</h2>
    <div class=g3>
      {% for n,i,t in [('Roads & Potholes','road','Damaged roads, potholes, broken pavements'),('Drainage & Sewage','drop','Overflowing drains, sewage blockages, sanitation'),('Garbage & Solid Waste','trash','Uncollected garbage, open dumping, overflowing bins'),('Drinking Water Supply','drop','Water pipeline bursts, contamination, supply disruption'),('Streetlights & Poles','bulb','Non-functional streetlights, broken poles, dark corridors'),('Public Safety Emergencies','alert','Live sparking wires, open manholes, structural collapse')] %}
      <div class=svc>
        <div class=ico>{{ic(i,24)}}</div>
        <b>{{n}}</b>
        <p class=hint style="margin:6px 0 0">{{t}}</p>
      </div>
      {% endfor %}
    </div>
  </div>
</section>

<section class=wrap id=how>
  <h2>{{tr('How It Works')}}</h2>
  <div class="g3 steps">
    {% for n,t,d in [(1,'Submit with Evidence','Describe the issue in English, Telugu or Hindi and upload photo/video.'),(2,'Auto-Categorization','Smart municipal rules assign the accurate department category automatically.'),(3,'Spatial Duplicate Clustering','Reports within 100 meters are grouped into a single municipal work task.'),(4,'Verified Resolution','Crews inspect and resolve the grievance with photo verification and citizen notification.')] %}
    <div class=svc>
      <div class=n>{{n}}</div>
      <b>{{t}}</b>
      <p class=hint style="margin:6px 0 0">{{d}}</p>
    </div>
    {% endfor %}
  </div>
</section>

<section class=wrap id=contact>
  <h2>Contact Information</h2>
  <p><b>Toll-free Civic Helpline:</b> {{site.phone}}<br><b>Support Email:</b> {{site.email}}<br><b>Administrative Office:</b> {{site.office}}</p>
</section>

<footer>
  <div class=in>
    <span><b>Nagara Seva</b><br>{{tr('subtitle')}} &copy; 2026.</span>
    <span>Government of Andhra Pradesh — Municipal Administration &amp; Urban Development.</span>
  </div>
</footer>
{% endblock %}""",

    "public_track": """{% extends 'base' %}{% from 'm' import ic, bd %}{% block pub %}
<div class="card center" style="max-width:540px">
  <h2>{{tr('Track Complaint')}}</h2>
  <p class=hint>Check the live redressal status of your grievance. Enter your reference number below.</p>
  <form method=get action=/track style="margin-bottom:20px">
    <div class=fld>
      <label>Complaint Reference Number</label>
      <div style="display:flex;gap:6px">
        <input name=ref value="{{ref}}" placeholder="e.g. CIV-2026-000001" required style="text-transform:uppercase">
        <button class="btn saf" type=submit>Search</button>
      </div>
    </div>
  </form>
  {% if result and result!='not_found' %}
    <div class="card hd" style="border:1px solid var(--line)">
      <div class=ch style="justify-content:space-between">
        <b>{{result.ref}}</b>
        {{bd(result.status)}}
      </div>
      <div class=cb>
        <p><b>Category:</b> {{result.cat}}</p>
        <p><b>Location:</b> {{result.loc}}</p>
        <p><b>Submitted Date:</b> {{result.submitted}}</p>
        <p><b>Estimated SLA:</b> {{result.sla[2]}} {{tr('days from submission')}}</p>
        {% if result.linked %}
          <p class=hint>ℹ️ Linked to {{result.n}} citizen reports from the same area for unified municipal action.</p>
        {% endif %}
      </div>
    </div>
  {% elif result=='not_found' %}
    <div class=msg style="background:#ffebee;border-color:#ef9a9a;color:#c62828">
      No complaint found with reference number <b>{{ref}}</b>. Please verify and retry.
    </div>
  {% endif %}
</div>
{% endblock %}""",

    # Modern Government Portal Login Screen (styled like Puramithra / CDMA AP)
    "login": """{% extends 'base' %}{% block pub %}
<div class=gov-auth-container>
  <div class=gov-card>
    <div class=gov-card-top>
      <div class=gov-emblem-wrap>
        """ + SVG_LOGO + """
      </div>
      <div class=gov-state-title>Government of Andhra Pradesh</div>
      <div class=gov-dept-title>Municipal Administration &amp; Urban Development Department</div>
      <div class=gov-portal-title>Nagara Seva</div>
      <div class=gov-card-divider></div>
      <h2 class=gov-card-heading>{{title}}</h2>
      <p class=gov-card-sub>Official Municipal Grievance Redressal Gateway</p>
    </div>

    <!-- Quick Switcher Tabs between Portals -->
    <div class=gov-card-tabs>
      <a href=/login class="{{'active' if 'Citizen' in title}}">Citizen</a>
      <a href=/staff/login class="{{'active' if 'Staff' in title}}">Staff / Crew</a>
      <a href=/commissioner/login class="{{'active' if 'Commissioner' in title}}">Commissioner</a>
    </div>

    <form method=post>
      <input type=hidden name=_csrf value="{{csrf()}}">
      <div class=gov-input-group>
        <label><span>Registered Email Address</span></label>
        <input type=email name=email required placeholder="Enter registered email" autofocus>
      </div>
      <div class=gov-input-group>
        <label>
          <span>Password</span>
          <a href=/forgot-password class=hint style="text-decoration:none">Forgot?</a>
        </label>
        <div class=pw>
          <input type=password name=password required placeholder="Enter password">
          <button type=button onclick=eye(this) aria-label="Show or hide password">Show</button>
        </div>
      </div>

      <button type=submit class=btn-gov-primary>Sign In to Nagara Seva</button>
    </form>

    <div class=gov-card-footer>
      {% if 'Citizen' in title %}
        <p style="margin:0 0 8px">New resident? <a href=/register style="font-weight:700">Register as a Citizen</a></p>
      {% endif %}
      <p style="margin:0 0 6px">Toll-Free Civic Helpline: <b>1800-425-0001</b></p>
      <div class=gov-secure-badge>
        🔒 Official AP Municipal Governance Portal · 256-bit SSL Encrypted
      </div>
    </div>
  </div>
</div>
{% endblock %}""",

    "register": """{% extends 'base' %}{% from 'm' import pw %}{% block pub %}
<div class=gov-auth-container>
  <div class=gov-card style="max-width:500px">
    <div class=gov-card-top>
      <div class=gov-emblem-wrap>
        """ + SVG_LOGO + """
      </div>
      <div class=gov-state-title>Government of Andhra Pradesh</div>
      <div class=gov-dept-title>Municipal Administration &amp; Urban Development Department</div>
      <div class=gov-portal-title>Nagara Seva</div>
      <div class=gov-card-divider></div>
      <h2 class=gov-card-heading>Citizen Registration</h2>
      <p class=gov-card-sub>Create your verified citizen account for civic redressal</p>
    </div>

    <form method=post>
      <input type=hidden name=_csrf value="{{csrf()}}">
      <div class=gov-input-group>
        <label>Full Legal Name</label>
        <input name=name required placeholder="Enter your full name" autofocus>
      </div>
      <div class=gov-input-group>
        <label>Email Address</label>
        <input type=email name=email required placeholder="name@example.com">
      </div>
      <div class=gov-input-group>
        <label>Password (8+ chars with letters &amp; digit)</label>
        <div class=pw>
          <input type=password name=password required placeholder="Create strong password">
          <button type=button onclick=eye(this)>Show</button>
        </div>
      </div>
      <div class=gov-input-group>
        <label>Confirm Password</label>
        <div class=pw>
          <input type=password name=confirm required placeholder="Repeat password">
          <button type=button onclick=eye(this)>Show</button>
        </div>
      </div>
      <div style="margin-bottom:16px">
        <label style="font-weight:400;font-size:12.5px">
          <input type=checkbox name=terms required> I accept the Municipal Citizen Charter &amp; Privacy Policy
        </label>
      </div>
      <button class=btn-gov-primary type=submit>Create Citizen Account</button>
    </form>

    <div class=gov-card-footer>
      <p style="margin:0">Already registered? <a href=/login style="font-weight:700">Citizen Sign In</a></p>
    </div>
  </div>
</div>
{% endblock %}""",

    "forgot_password": """{% extends 'base' %}{% block pub %}
<div class=gov-auth-container>
  <div class=gov-card>
    <div class=gov-card-top>
      <div class=gov-emblem-wrap>
        """ + SVG_LOGO + """
      </div>
      <div class=gov-state-title>Government of Andhra Pradesh</div>
      <div class=gov-portal-title>Nagara Seva</div>
      <div class=gov-card-divider></div>
      <h2 class=gov-card-heading>Reset Password</h2>
      <p class=gov-card-sub>Enter registered municipal email to receive instructions</p>
    </div>
    <form method=post>
      <input type=hidden name=_csrf value="{{csrf()}}">
      <div class=gov-input-group>
        <label>Registered Email Address</label>
        <input type=email name=email required placeholder="name@example.com" autofocus>
      </div>
      <button class=btn-gov-primary type=submit>Send Reset Instructions</button>
    </form>
    <div class=gov-card-footer>
      <p style="margin:0"><a href=/login style="font-weight:700">← Back to Login</a></p>
    </div>
  </div>
</div>
{% endblock %}""",

    "profile": """{% extends 'base' %}{% block body %}
""" + head("{{tr('Profile')}}", "Account settings and portal preferences.") + """
<div class=two>
  <div class=card>
    <h2>Account Information</h2>
    <p><b>Name:</b> {{u.name}}</p>
    <p><b>Email:</b> {{u.email}}</p>
    <p><b>Portal Role:</b> <span class="bd SUBMITTED">{{u.role}}</span></p>
    <p><b>Member Since:</b> {{u.created[:10]}}</p>
    <a href=/change-password class="btn ol sm" style="margin-top:10px">{{tr('Change Password')}}</a>
  </div>
  <div class=card>
    <h2>{{tr('Preferences')}}</h2>
    <form method=post action=/preferences>
      <input type=hidden name=_csrf value="{{csrf()}}">
      <div class=fld>
        <label>{{tr('Display Theme')}}</label>
        <select name=theme>
          <option value=light {{'selected' if theme=='light'}}>☀️ {{tr('Light')}}</option>
          <option value=dark {{'selected' if theme=='dark'}}>🌙 {{tr('Dark')}}</option>
        </select>
      </div>
      <div class=fld>
        <label>{{tr('Preferred Language')}}</label>
        <select name=lang>
          <option value=en {{'selected' if lang=='en'}}>English</option>
          <option value=te {{'selected' if lang=='te'}}>తెలుగు (Telugu)</option>
          <option value=hi {{'selected' if lang=='hi'}}>हिंदी (Hindi)</option>
        </select>
      </div>
      <button class="btn saf sm" type=submit>{{tr('Save Preferences')}}</button>
    </form>
  </div>
</div>
{% endblock %}""",

    "change_password": """{% extends 'base' %}{% from 'm' import pw %}{% block body %}
""" + head("{{tr('Change Password')}}", "Protect your account with a secure password.") + """
<div class="card center" style="margin-left:0">
  <form method=post>
    <input type=hidden name=_csrf value="{{csrf()}}">
    {{pw('current','Current Password')}}
    {{pw('password','New Password (8+ characters, letters & digit)')}}
    {{pw('confirm','Confirm New Password')}}
    <button class="btn saf" type=submit>{{tr('Change Password')}}</button>
  </form>
</div>
{% endblock %}""",

    # Citizen Portal: Strict exclusion of Priority Information
    "citizen": """{% extends 'base' %}{% from 'm' import ic, bd, tl %}{% block body %}
{% if page=='new' %}
""" + head("{{tr('Submit Complaint')}}", "Describe the problem in English, Telugu, or Hindi. The category is automatically determined.") + """
<form method=post action="/citizen?p=new" enctype=multipart/form-data>
  <input type=hidden name=_csrf value="{{csrf()}}">
  <input type=hidden name=lat id=lat><input type=hidden name=lng id=lng>
  <div class=card>
    <h2 class=sec><i>1</i>Issue Description (Automatic Categorization)</h2>
    <div class=fld>
      <label>{{tr('Description')}} <span class=cnt id=c1>0/150</span></label>
      <textarea name=descr rows=3 maxlength=150 required oninput="c1.textContent=this.value.length+'/150'" placeholder="e.g. Large pothole near the colony entrance, vehicles are getting damaged"></textarea>
      <p class=hint>No manual category dropdown needed. Nagara Seva automatically assigns the appropriate municipal department.</p>
    </div>
  </div>

  <link rel=stylesheet href="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.css">
  <script src="https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.js"></script>
  <div class=card>
    <h2 class=sec><i>2</i>{{tr('Location')}}</h2>
    <div class=fld>
      <label>Search colony, street or landmark</label>
      <input id=q autocomplete=off placeholder="Type to search landmark or area...">
      <div id=sg></div>
    </div>
    <div style="margin:10px 0">
      <button type=button class="ol btn" id=gpsb>{{ic('pin')}} Use My Current Location</button>
      <span class=hint id=gs>Or click on the map to pinpoint the exact problem spot.</span>
    </div>
    <div id=map style="height:300px;border-radius:8px;margin:10px 0;border:1px solid var(--line)"></div>
    <p class=hint id=addr>No map point selected yet.</p>
    <input type=hidden name=acc id=acc><input type=hidden name=addr id=fa><input type=hidden name=locality id=lo><input type=hidden name=city id=ci><input type=hidden name=postal id=po>
    <div class=fld>
      <label>Colony, Street and House Number Address <span class=cnt id=c2>0/150</span></label>
      <input name=loc id=locin maxlength=150 required oninput="c2.textContent=this.value.length+'/150'">
    </div>
  </div>

  <div class=card>
    <h2 class=sec><i>3</i>Photo / Video Evidence</h2>
    <div class=drop id=dz onclick="f.click()">
      <div>{{ic('upload',32)}}</div>
      <b>Drag and drop a photo or video, or click to browse</b>
      <div class=hint>JPG, PNG, MP4, MOV · Maximum 50 MB</div>
      <div id=pv></div>
    </div>
    <input type=file name=evidence id=f accept=".jpg,.jpeg,.png,.mp4,.mov" required style="position:absolute;opacity:0;width:1px;height:1px">
  </div>

  <div class=card>
    <h2 class=sec><i>4</i>Declaration</h2>
    <label style="font-weight:400"><input type=checkbox name=declare required> I declare that this grievance is genuine to the best of my knowledge.</label>
    <br><br>
    <button class="btn saf" style="padding:11px 24px">{{tr('Submit Complaint')}}</button>
  </div>
</form>

<script>
const G={s:"{{site.geo_search}}",r:"{{site.geo_rev}}",t:"{{site.tiles}}"};
let mk=null;
const map=L.map('map').setView([16.5062,80.648],12);
L.tileLayer(G.t,{maxZoom:19,attribution:'&copy; OpenStreetMap contributors'}).addTo(map);
const $=i=>document.getElementById(i);
async function rev(la,ln){
  try{
    const r=await fetch(G.r+'?format=jsonv2&addressdetails=1&lat='+la+'&lon='+ln);
    if(!r.ok)throw 0;
    const d=await r.json(),a=d.address||{};
    $('fa').value=d.display_name||'';$('lo').value=a.suburb||a.neighbourhood||a.road||'';$('ci').value=a.city||a.town||a.village||'';$('po').value=a.postcode||'';
    $('addr').textContent='Selected: '+(d.display_name||'(no address found)');
    if(!$('locin').value&&d.display_name){$('locin').value=d.display_name.slice(0,150);$('c2').textContent=$('locin').value.length+'/150'}
  }catch(e){$('addr').textContent='Coordinates saved ('+la.toFixed(4)+','+ln.toFixed(4)+'). Please verify typed address.'}
}
function setPt(la,ln,acc){
  if(mk)mk.setLatLng([la,ln]);
  else{mk=L.marker([la,ln],{draggable:true}).addTo(map);mk.on('dragend',e=>{const p=e.target.getLatLng();setPt(p.lat,p.lng,null)})}
  $('lat').value=la.toFixed(6);$('lng').value=ln.toFixed(6);$('acc').value=acc||'';
  map.setView([la,ln],17);rev(la,ln)
}
map.on('click',e=>setPt(e.latlng.lat,e.latlng.lng,null));
$('gpsb').onclick=()=>{
  if(!navigator.geolocation){$('gs').textContent='Geolocation not supported.';return}
  $('gs').textContent='Acquiring GPS fix...';
  navigator.geolocation.getCurrentPosition(p=>{
    $('gs').textContent='GPS fix acquired (~'+Math.round(p.coords.accuracy)+'m accuracy).';
    setPt(p.coords.latitude,p.coords.longitude,p.coords.accuracy)
  },e=>{$('gs').textContent='GPS unavailable. Tap map or type address.'},{enableHighAccuracy:true,timeout:10000})
};
let tm;
$('q').oninput=e=>{
  clearTimeout(tm);const v=e.target.value.trim();if(v.length<3){$('sg').innerHTML='';return}
  tm=setTimeout(async()=>{
    try{
      const r=await fetch(G.s+'?format=jsonv2&limit=5&countrycodes=in&q='+encodeURIComponent(v));
      const d=await r.json();$('sg').innerHTML='';
      d.forEach(x=>{
        const b=document.createElement('button');b.type='button';b.className='ol btn sm';
        b.style.cssText='display:block;margin:3px 0;width:100%;text-align:left';b.textContent=x.display_name;
        b.onclick=()=>{setPt(+x.lat,+x.lon,null);$('sg').innerHTML=''};$('sg').appendChild(b)
      })
    }catch(_){$('sg').textContent='Search unavailable. Tap map directly.'}
  },500)
};
const dz=$('dz'),f=$('f'),pv=$('pv');
function show(){const x=f.files[0];if(!x)return;const u=URL.createObjectURL(x);pv.innerHTML=(x.type.startsWith('video')?'<video controls src="'+u+'"></video>':'<img src="'+u+'">')+'<div class=hint>'+x.name.replace(/[<>&"]/g,'')+'</div>'}
f.onchange=show;
['dragover','dragenter'].forEach(e=>dz.addEventListener(e,x=>{x.preventDefault();dz.classList.add('on')}));
['dragleave','drop'].forEach(e=>dz.addEventListener(e,x=>{x.preventDefault();dz.classList.remove('on')}));
dz.addEventListener('drop',x=>{f.files=x.dataTransfer.files;show()});
</script>

{% elif page=='list' %}
""" + head("{{tr('My Complaints')}}", "Live status of your submitted civic reports.") + """
<div class="card hd">
  <div class=tw>
    <table>
      <!-- CITIZEN TABLE: STRICTLY NO PRIORITY COLUMNS -->
      <tr><th>{{tr('Reference')}}<th>{{tr('Description')}}<th>{{tr('Location')}}<th>{{tr('Submitted')}}<th>{{tr('Status')}}<th>{{tr('SLA Target')}}<th>{{tr('Action')}}</tr>
      {% for r in rows %}
      <tr>
        <td><b>{{r.ref}}</b></td>
        <td>{{r.descr}}</td>
        <td>{{r.loc}}</td>
        <td>{{r.created[:10]}}</td>
        <td>{{bd(r.status)}}</td>
        <td>7 {{tr('days')}}</td>
        <td><a class="btn ol sm" href="/citizen/c/{{r.id}}">{{tr('View Details')}}</a></td>
      </tr>
      {% else %}
      <tr><td colspan=7 style="text-align:center;padding:24px">No complaints submitted yet. <a href="/citizen?p=new">{{tr('Submit New Complaint')}}</a>.</td></tr>
      {% endfor %}
    </table>
  </div>
</div>

{% elif page=='profile' %}
""" + head("{{tr('Profile')}}") + """
<div class=card>
  <p><b>Name:</b> {{u.name}}</p>
  <p><b>Email:</b> {{u.email}}</p>
  <p><b>Registered Date:</b> {{u.created[:10]}}</p>
  <p class=hint>Notifications are delivered to this email address.</p>
</div>

{% else %}
""" + head("{{tr('Dashboard')}}", "Welcome back, " + "{{u.name}}") + """
<div class=stats>
  <div class=stat><b>{{total}}</b><span>{{tr('Total Complaints')}}</span></div>
  <div class="stat s"><b>{{cnt.SUBMITTED}}</b><span>{{tr('Submitted')}}</span></div>
  <div class=stat><b>{{cnt.DISPATCHED+cnt.IN_PROGRESS}}</b><span>{{tr('In Progress')}}</span></div>
  <div class="stat g"><b>{{cnt.COMPLETED}}</b><span>{{tr('Resolved')}}</span></div>
</div>
<div class=card>
  <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:14px">
    <h2 style="margin:0">{{tr('Recent Grievances')}}</h2>
    <a class="btn saf sm" href="/citizen?p=new">{{tr('Submit New Complaint')}}</a>
  </div>
  <div class=tw>
    <table>
      <tr><th>{{tr('Reference')}}<th>{{tr('Description')}}<th>{{tr('Status')}}<th>{{tr('Date')}}</tr>
      {% for r in rows[:5] %}
      <tr>
        <td><a href="/citizen/c/{{r.id}}"><b>{{r.ref}}</b></a></td>
        <td>{{r.descr}}</td>
        <td>{{bd(r.status)}}</td>
        <td>{{r.created[:10]}}</td>
      </tr>
      {% else %}
      <tr><td colspan=4 style="text-align:center;padding:16px">No recent complaints.</td></tr>
      {% endfor %}
    </table>
  </div>
</div>
{% endif %}
{% endblock %}""",

    # Citizen Detail View: Strictly NO Priority Information
    "detail": """{% extends 'base' %}{% from 'm' import bd, tl %}{% block body %}
""" + head("Complaint {{c.ref}}", "{{c.cat}} · Submitted {{c.created[:10]}}") + """
<div class=card>
  <h2>Redressal Progress</h2>
  {{tl(st)}}
  {% if c.cluster_id %}
    <p class=hint>ℹ️ Linked with local neighborhood reports for unified action.</p>
  {% endif %}
</div>
<div class=two>
  <div class=card>
    <h2>Grievance Details</h2>
    <p><b>Description:</b><br>{{c.descr}}</p>
    <p><b>Location:</b><br>{{c.loc}}</p>
    <p><b>Category:</b> {{c.cat}}</p>
    <!-- Priority removed for citizens -->
    <p><b>{{tr('Status')}}:</b> {{bd(st)}}</p>
    <p><b>{{tr('SLA Target')}}:</b> 7 {{tr('days from submission')}}</p>
    <p><b>Evidence:</b> <a href="/media/{{c.id}}" target=_blank class="btn ol sm">View Attached File</a></p>
  </div>
  <div class=card>
    <h2>Audit Trail</h2>
    {% for h in hist %}
      <p style="margin:0 0 10px;padding-bottom:8px;border-bottom:1px solid var(--line)">
        <b>{{h.action.replace('_',' ').title()}}</b><br>
        <span class=hint>{{h.at.replace('T',' ')[:16]}} UTC</span>
      </p>
    {% else %}
      <p class=hint>No events logged yet.</p>
    {% endfor %}
  </div>
</div>
<a class="btn ol" href="/citizen?p=list">← Back to {{tr('My Complaints')}}</a>
{% endblock %}""",

    # Admin & Worker Queue: Full Priority calculation & override controls maintained
    "staff": """{% extends 'base' %}{% from 'm' import bd %}{% block body %}
""" + head("{{'Complaint Queue (Admin)' if u.role=='ADMIN' else 'Assigned Tasks (Field Worker)'}}", "{{'Prioritized by severity, safety hazards, and citizen consensus.' if u.role=='ADMIN' else 'Assigned municipal tasks to inspect, repair, and complete.'}}") + """
<div class=stats>
  <div class=stat><b>{{rows|length}}</b><span>{{tr('Unique Issues')}}</span></div>
  <div class="stat s"><b>{{rows|selectattr('c.status','equalto','SUBMITTED')|list|length}}</b><span>{{tr('Awaiting Dispatch')}}</span></div>
  <div class=stat><b>{{(rows|selectattr('c.status','equalto','DISPATCHED')|list|length)+(rows|selectattr('c.status','equalto','IN_PROGRESS')|list|length)}}</b><span>{{tr('Dispatched / Active')}}</span></div>
  <div class="stat g"><b>{{rows|selectattr('c.status','equalto','COMPLETED')|list|length}}</b><span>{{tr('Completed')}}</span></div>
</div>

<div class="card hd">
  <div class=tw>
    <table>
      <tr><th>{{tr('Reference')}}<th>Issue &amp; Location<th>Reports<th>{{tr('Priority')}}<th>{{tr('Pending')}}<th>{{tr('Status')}}<th>{{tr('Actions')}}</tr>
      {% for r in rows %}
      {% set c=r.c %}
      <tr>
        <td>
          <b>{{c.ref}}</b><br>
          <a href="/media/{{c.id}}" target=_blank class=hint>Media</a> · 
          <a href="/staff/{{c.id}}/evidence" class=hint>SHA-256</a>
        </td>
        <td>
          <b>{{c.cat}}</b><br>
          {{c.descr}}<br>
          <span class=hint>{{c.loc}}</span><br>
          <span class=hint>AI Cat: {{c.pred_cat}} ({{((c.cat_conf or 0)*100)|round|int}}%){% if c.confirmed_cat %} · Confirmed: {{c.confirmed_cat}}{% endif %}</span>
          {% if c.ovr_level %}<br><span class="bd CRITICAL" title="Overridden by Officer">OVERRIDDEN: {{c.ovr_level}}</span>{% endif %}
          {% if c.analysis_status and c.analysis_status!='OK' %}<br><span class="bd CRITICAL">{{c.analysis_status}}</span>{% endif %}
          {% for f in r.flags %}<br><span class=hint style="color:#d97706">⚠ {{f}}</span>{% endfor %}
        </td>
        <td>
          {{r.n}}{% if r.links %}<br><span class=hint>{{r.links|join(', ')}}</span>{% endif %}
          {% if u.role=='ADMIN' and r.n>1 %}<br><a href=/staff/{{c.id}}/cluster class="btn ol sm" style="margin-top:4px;padding:2px 6px">Manage cluster</a>{% endif %}
        </td>
        <td>
          {{bd(c.ovr_level or c.prio_level or c.sev)}}<br>
          <b>{{r.score}}/100</b><br>
          <button type=button class="btn ol sm" style="padding:2px 6px;font-size:11px;margin-top:4px" onclick="openWhyModal({{c.id}})">Why? (Breakdown)</button>
          {% if u.role in ('ADMIN','COMMISSIONER') %}
            <button type=button class="btn saf sm" style="padding:2px 6px;font-size:11px;margin-top:4px" onclick="openOverrideModal({{c.id}},'{{c.ref}}','{{c.ovr_level or c.prio_level or c.sev}}')">Override</button>
          {% endif %}
        </td>
        <td>
          {{r.age}} d
          {% if r.overdue %}<br><span class="bd CRITICAL">Overdue</span>{% endif %}
        </td>
        <td>{{bd(c.status)}}</td>
        <td>
          {% if c.status=='SUBMITTED' and u.role=='ADMIN' %}
            <form method=post action=/staff/{{c.id}}/dispatch style="margin-bottom:6px">
              <input type=hidden name=_csrf value="{{csrf()}}">
              <select name=worker_id style="margin-bottom:4px;font-size:12px;padding:4px">
                {% for w in workers %}<option value={{w.id}}>{{w.name}}</option>{% endfor %}
              </select>
              <button class="saf sm" type=submit>Dispatch</button>
            </form>
          {% endif %}
          {% if c.status=='DISPATCHED' %}
            <form method=post action=/staff/{{c.id}}/start style="margin-bottom:4px">
              <input type=hidden name=_csrf value="{{csrf()}}">
              <button class="sm" type=submit>Mark In Progress</button>
            </form>
          {% endif %}
          {% if c.status=='IN_PROGRESS' %}
            <form method=post action=/staff/{{c.id}}/complete style="margin-bottom:4px">
              <input type=hidden name=_csrf value="{{csrf()}}">
              <button class="gr sm" type=submit>Mark Completed</button>
            </form>
          {% endif %}
          {% if u.role=='ADMIN' %}
            <form method=post action=/staff/{{c.id}}/reanalyze style="margin-bottom:4px">
              <input type=hidden name=_csrf value="{{csrf()}}">
              <button class="ol sm" type=submit title="Recomputes AI severity, priority, and scoring factors using current complaint description, linked reports, and updated scoring rules. Original AI analysis history remains auditable.">Re-run Analysis</button>
            </form>
            <form method=post action=/staff/{{c.id}}/category>
              <input type=hidden name=_csrf value="{{csrf()}}">
              <select name=category style="margin-bottom:4px;font-size:12px;padding:4px">
                {% for k in cats %}<option {{'selected' if k==c.cat}}>{{k}}</option>{% endfor %}
              </select>
              <button class="ol sm" type=submit>Confirm Category</button>
            </form>
          {% endif %}
        </td>
      </tr>
      {% else %}
      <tr><td colspan=7 style="text-align:center;padding:24px">No complaints found.</td></tr>
      {% endfor %}
    </table>
  </div>
</div>

<!-- Refactored Priority "Why?" Explanation Modal -->
<div class=modal-overlay id=whyModal>
  <div class=modal-box>
    <div class=modal-hdr>
      <h3>Priority Calculation Breakdown</h3>
      <button class=modal-close onclick="closeWhyModal()">✕</button>
    </div>
    <div id=whyContent>
      <p class=hint>Loading priority breakdown...</p>
    </div>
  </div>
</div>

<!-- Manual Priority Override Modal -->
<div class=modal-overlay id=ovrModal>
  <div class=modal-box style="max-width:480px">
    <div class=modal-hdr>
      <h3>Manual Priority Override</h3>
      <button class=modal-close onclick="closeOverrideModal()">✕</button>
    </div>
    <form id=ovrForm method=post action="">
      <input type=hidden name=_csrf value="{{csrf()}}">
      <p class=hint id=ovrRefLabel></p>
      <div class=fld>
        <label>New Priority Level</label>
        <select name=new_level id=ovrLevelSelect required>
          <option value=LOW>LOW</option>
          <option value=MEDIUM>MEDIUM</option>
          <option value=HIGH>HIGH</option>
          <option value=CRITICAL>CRITICAL</option>
        </select>
      </div>
      <div class=fld>
        <label>Mandatory Override Justification (Min 10 characters)</label>
        <textarea name=reason id=ovrReason rows=3 required placeholder="Specify administrative or field reason (e.g. VIP route, hospital hazard, etc.)"></textarea>
      </div>
      <p class=hint>The original baseline score and level will remain permanently recorded in the audit trail.</p>
      <button class="btn saf" type=submit>Apply Priority Override</button>
    </form>
  </div>
</div>

<script>
async function openWhyModal(cid){
  const m=document.getElementById('whyModal');
  const cnt=document.getElementById('whyContent');
  m.classList.add('open');
  cnt.innerHTML='<p class=hint>Loading detailed priority factors...</p>';
  try{
    const r=await fetch('/api/priority_detail/'+cid);
    const d=await r.json();
    let h='<div style="margin-bottom:14px"><b>Reference:</b> '+d.ref+' · <b>Category:</b> '+d.cat+'<br>';
    if(d.overridden){
      h+='<span class="bd CRITICAL" style="margin-top:6px">OFFICER OVERRIDE APPLIED: '+d.final_level+'</span><br><span class=hint>Reason: '+d.ovr_reason+'</span><br>';
      h+='<span class=hint>Baseline Suggestion: <b>'+d.ai_level+'</b> (Score: '+d.score+'/100)</span>';
    } else {
      h+='<b>Calculated Priority:</b> <span class="bd '+d.final_level+'">'+d.final_level+' ('+d.score+'/100)</span>';
    }
    h+='</div>';
    h+='<div style="border-top:1px solid var(--line);padding-top:10px">';
    d.breakdown.forEach(b=>{
      const pct=Math.round((b.pts/b.max)*100);
      h+='<div class=prio-item><div><b>'+b.label+'</b><br><span class=hint>'+b.desc+'</span></div>';
      h+='<div style="text-align:right"><b>'+b.pts+' / '+b.max+' pts</b><div class=prio-bar style="width:100px"><div class=prio-bar-fill style="width:'+pct+'%"></div></div></div></div>';
    });
    h+='</div>';
    h+='<p class=hint style="margin-top:14px;background:var(--bg);padding:10px;border-radius:6px"><b>Summary Engine String:</b> '+d.expl+'</p>';
    cnt.innerHTML=h;
  }catch(e){
    cnt.innerHTML='<p style="color:#c62828">Failed to load priority breakdown. Please retry.</p>';
  }
}
function closeWhyModal(){document.getElementById('whyModal').classList.remove('open')}
function openOverrideModal(cid,ref,currentLevel){
  document.getElementById('ovrForm').action='/staff/'+cid+'/override_priority';
  document.getElementById('ovrRefLabel').textContent='Overriding Complaint '+ref+' (Current: '+currentLevel+')';
  document.getElementById('ovrLevelSelect').value=currentLevel;
  document.getElementById('ovrModal').classList.add('open');
}
function closeOverrideModal(){document.getElementById('ovrModal').classList.remove('open')}
</script>
{% endblock %}""",

    "evidence": """{% extends 'base' %}{% from 'm' import ic, bd %}{% block body %}
""" + head("Evidence Inspection & Integrity Verification", "Complaint {{c.ref}} · SHA-256 Byte Verification &amp; YOLO Vision Detections") + """
<div class=two>
  <div class=card>
    <h2>Original Submission Details</h2>
    <p><b>Complaint:</b> {{c.ref}}</p>
    <p><b>Description:</b> {{c.descr}}</p>
    <p><b>Location:</b> {{c.loc}}</p>
    <p><b>Category:</b> {{c.cat}}</p>
  </div>
  <div class=card>
    <h2>Integrity Standards</h2>
    <p><span class="bd VERIFIED">VERIFIED</span> Exact byte match with submitted SHA-256 hash.</p>
    <p><span class="bd MODIFIED">MODIFIED</span> Hash mismatch: file has been tampered with or altered.</p>
    <p><span class="bd MISSING">MISSING</span> Evidence media file missing from storage.</p>
  </div>
</div>

<div class="card hd">
  <div class=ch>Evidence Files in Cluster ({{items|length}} report{{'s' if items|length>1}})</div>
  <div class=cb>
    {% for it in items %}
      <div style="padding:16px;border:1px solid var(--line);border-radius:8px;margin-bottom:14px;background:var(--bg)">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:10px">
          <b>Report: {{it.m.ref}} (Citizen ID: {{it.m.user_id}})</b>
          <span class="bd {{it.status}}">{{it.status}}</span>
        </div>
        <div class=two>
          <div>
            <p style="margin:0 0 6px"><b>Recorded SHA-256:</b><br><code style="font-size:12px">{{it.m.sha or 'None'}}</code></p>
            <p style="margin:0 0 6px"><b>Actual File SHA-256:</b><br><code style="font-size:12px">{{it.actual_sha or 'Not Found'}}</code></p>
            <p><a href="/media/{{it.m.id}}" target=_blank class="btn ol sm">View Attached File</a></p>
          </div>
          <div>
            <b>Exact Byte-Level Duplicates (SHA-256 Match):</b>
            {% if it.dups %}
              <p class=hint style="color:#d97706">⚠ Exact identical byte file uploaded in {{it.dups|length}} other complaint(s):</p>
              <ul>{% for d in it.dups %}<li><a href="/staff/{{d.id}}/evidence"><b>{{d.ref}}</b></a></li>{% endfor %}</ul>
            {% else %}
              <p class=hint>✓ Unique byte hash across the database. No identical file collisions.</p>
            {% endif %}

            <b style="display:block;margin-top:10px">Civic Issue Vision Detections (YOLO11n):</b>
            {% if it.visual %}
              <ul style="margin:4px 0 0;padding-left:20px">
                {% for v in it.visual %}
                  <li><b>{{v.class.title()}}</b> (Confidence: {{((v.confidence)*100)|round|int}}%)</li>
                {% endfor %}
              </ul>
            {% else %}
              <p class=hint>No automated visual issue objects detected.</p>
            {% endif %}
          </div>
        </div>
      </div>
    {% endfor %}
  </div>
</div>
<a class="btn ol" href="/staff">← Back to Tasks Queue</a>
{% endblock %}""",

    "commissioner": """{% extends 'base' %}{% from 'm' import bd %}{% block body %}
""" + head("Commissioner Executive Intelligence Dashboard", "Live municipal analytics, automated SLA performance, and priority override controls.") + """
<script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.0/dist/chart.umd.min.js"></script>

<div class=stats>
  <div class=stat><b>{{s.reports}}</b><span>{{tr('Total Complaints')}}</span></div>
  <div class=stat><b>{{s.unique}}</b><span>{{tr('Unique Issues')}}</span></div>
  <div class="stat s"><b>{{s.dups}}</b><span>Duplicates Linked</span></div>
  <div class="stat s"><b>{{s.pending}}</b><span>{{tr('Awaiting Dispatch')}}</span></div>
  <div class=stat><b>{{s.dispatched}}</b><span>Dispatched</span></div>
  <div class=stat><b>{{s.progress}}</b><span>{{tr('In Progress')}}</span></div>
  <div class="stat g"><b>{{s.done}}</b><span>{{tr('Resolved')}}</span></div>
  <div class="stat r"><b>{{s.overdue}}</b><span>{{tr('Overdue')}} (&gt;{{sla}}d)</span></div>
  <div class="stat r"><b>{{s.crit}}</b><span>High / Critical</span></div>
  <div class=stat><b>{{s.sla_pct if s.sla_pct is not none else 100}}%</b><span>SLA Met</span></div>
</div>

<div class=two>
  <div class=card>
    <h2>1. Complaints by Locality / Ward</h2>
    <div style="height:260px"><canvas id="chartWard"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Ward / Locality<th>Issues</tr>
      {% for k,v in wards.items() %}<tr><td>{{k}}<td>{{v}}</tr>{% endfor %}
      </table>
    </details>
  </div>
  <div class=card>
    <h2>2. Complaint Categories Distribution</h2>
    <div style="height:260px"><canvas id="chartCat"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Category<th>Count</tr>
      {% for k,v in cats.items() %}<tr><td>{{k}}<td>{{v}}</tr>{% endfor %}
      </table>
    </details>
  </div>
</div>

<div class=two>
  <div class=card>
    <h2>3. Priority Level Breakdown</h2>
    <div style="height:260px"><canvas id="chartPrio"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Priority<th>Count</tr>
      {% for k,v in prios.items() %}<tr><td>{{k}}<td>{{v}}</tr>{% endfor %}
      </table>
    </details>
  </div>
  <div class=card>
    <h2>4. SLA Target Compliance</h2>
    <div style="height:260px"><canvas id="chartSla"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Compliance Target<th>Count</tr>
      <tr><td>Met Target (≤{{sla}} days)<td>{{s.done - s.overdue}}</tr>
      <tr><td>Exceeded Target<td>{{s.overdue}}</tr>
      </table>
    </details>
  </div>
</div>

<div class=two>
  <div class=card>
    <h2>5. Resolution Pipeline</h2>
    <div style="height:260px"><canvas id="chartRp"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Status<th>Count</tr>
      <tr><td>Open Pending<td>{{s.pending + s.dispatched + s.progress}}</tr>
      <tr><td>Completed<td>{{s.done}}</tr>
      </table>
    </details>
  </div>
  <div class=card>
    <h2>6. Intake vs Resolution Trend</h2>
    <div style="height:260px"><canvas id="chartMonth"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Period<th>Received<th>Resolved</tr>
      <tr><td>Current Cycle<td>{{s.reports}}<td>{{s.done}}</tr>
      </table>
    </details>
  </div>
</div>

<div class=two>
  <div class=card>
    <h2>7. Municipal Field Crew Workload</h2>
    <div style="height:260px"><canvas id="chartWorker"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Worker Name<th>Open Tasks<th>Completed</tr>
      {% for w in load %}<tr><td>{{w.name}}<td>{{w.open_n}}<td>{{w.done_n}}</tr>{% endfor %}
      </table>
    </details>
  </div>
  <div class=card>
    <h2>8. Duplicate Clustering Impact</h2>
    <div style="height:260px"><canvas id="chartDup"></canvas></div>
    <details style="margin-top:10px"><summary class=hint>Accessible Data Table</summary>
      <table style="margin-top:6px"><tr><th>Classification<th>Count</tr>
      <tr><td>Unique Primary Issues<td>{{s.unique}}</tr>
      <tr><td>Linked Duplicates (Redundant Dispatches Avoided)<td>{{s.dups}}</tr>
      </table>
    </details>
  </div>
</div>

<div class="card hd" style="margin-top:20px">
  <div class=ch>Open Work Orders Requiring Monitoring</div>
  <div class=tw>
    <table>
      <tr><th>Reference<th>Category<th>Location<th>Reports<th>Score<th>Days Pending<th>Status</tr>
      {% for r in open_ %}
      <tr>
        <td><b>{{r.c.ref}}</b></td>
        <td>{{r.c.cat}}</td>
        <td>{{r.c.loc}}</td>
        <td>{{r.n}}</td>
        <td><b>{{r.score}}</b> ({{bd(r.c.ovr_level or r.c.prio_level or r.c.sev)}})</td>
        <td>{{r.age}} d {% if r.overdue %}<span class="bd CRITICAL">Overdue</span>{% endif %}</td>
        <td>{{bd(r.c.status)}}</td>
      </tr>
      {% else %}
      <tr><td colspan=7 style="text-align:center;padding:20px">No open work orders.</td></tr>
      {% endfor %}
    </table>
  </div>
</div>

<script>
const cd = {{data|tojson}};
const teal='#004D40', gold='#D4AF37', sec='#0B5A53', red='#c62828';

new Chart(document.getElementById('chartWard'),{
  type:'bar',
  data:{labels:cd.ward.labels,datasets:[{label:'Issues',data:cd.ward.cols[0].values,backgroundColor:teal}]},
  options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}}}
});
new Chart(document.getElementById('chartCat'),{
  type:'doughnut',
  data:{labels:cd.cat.labels,datasets:[{data:cd.cat.cols[0].values,backgroundColor:[teal,gold,sec,'#00897b','#f57f17','#5c6bc0','#ab47bc']}]},
  options:{responsive:true,maintainAspectRatio:false}
});
new Chart(document.getElementById('chartPrio'),{
  type:'bar',
  data:{labels:cd.prio.labels,datasets:[{label:'Issues',data:cd.prio.cols[0].values,backgroundColor:['#2e7d32','#00838f','#f57f17',red]}]},
  options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}}}
});
new Chart(document.getElementById('chartSla'),{
  type:'pie',
  data:{labels:cd.sla.labels,datasets:[{data:cd.sla.cols[0].values,backgroundColor:[sec,red]}]},
  options:{responsive:true,maintainAspectRatio:false}
});
new Chart(document.getElementById('chartRp'),{
  type:'doughnut',
  data:{labels:cd.rp.labels,datasets:[{data:cd.rp.cols[0].values,backgroundColor:['#f57f17',sec]}]},
  options:{responsive:true,maintainAspectRatio:false}
});
new Chart(document.getElementById('chartMonth'),{
  type:'bar',
  data:{labels:cd.month.labels,datasets:[{label:'Received',data:cd.month.cols[0].values,backgroundColor:gold},{label:'Resolved',data:cd.month.cols[1].values,backgroundColor:teal}]},
  options:{responsive:true,maintainAspectRatio:false}
});
new Chart(document.getElementById('chartWorker'),{
  type:'bar',
  data:{labels:cd.worker.labels,datasets:[{label:'Open',data:cd.worker.cols[0].values,backgroundColor:'#f57f17'},{label:'Completed',data:cd.worker.cols[1].values,backgroundColor:teal}]},
  options:{responsive:true,maintainAspectRatio:false,scales:{x:{stacked:true},y:{stacked:true}}}
});
new Chart(document.getElementById('chartDup'),{
  type:'pie',
  data:{labels:cd.dup.labels,datasets:[{data:cd.dup.cols[0].values,backgroundColor:[teal,gold]}]},
  options:{responsive:true,maintainAspectRatio:false}
});
</script>
{% endblock %}""",

    "confirm": """{% extends 'base' %}{% block body %}
<h1>Please confirm the category</h1>
<p class=sub>The system read your description differently from the category you chose. Nothing has been submitted yet.</p>
<div class=card>
  <p><b>You chose:</b> {{d.ucat}}</p>
  <p><b>Suggested:</b> {{d.pred[0]}} <span class=hint>(confidence {{(d.pred[1]*100)|round|int}}%, method: {{d.pred[2]}})</span></p>
  <p class=hint>Description: {{d.descr}}</p>
  <form method=post action=/citizen/confirm>
    <input type=hidden name=_csrf value="{{csrf()}}">
    <button name=choice value=keep class=btn>Keep my category</button>
    <button name=choice value=ai class="btn saf">Use suggested category</button>
    <button name=choice value=cancel class="btn ol">Cancel</button>
  </form>
</div>
{% endblock %}""",

    "dups": """{% extends 'base' %}{% from 'm' import bd %}{% block body %}
<h1>Duplicate Detection Suggestions</h1>
<p class=sub>Potential duplicate reports awaiting administrator review. High confidence threshold: {{(high*100)|int}}%.</p>
{% for r in rows %}
<div class=card>
  <div class=two>
    <div style="padding:10px;background:var(--bg);border-radius:6px">
      <b>New Report: {{r.aref}}</b> · <span class=hint>{{r.acat}}</span><br>
      {{r.adesc}}<br>
      <span class=hint>{{r.aloc}}</span>
    </div>
    <div style="padding:10px;background:var(--bg);border-radius:6px">
      <b>Existing Issue: {{r.bref}}</b> · <span class=hint>{{r.bcat}}</span><br>
      {{r.bdesc}}<br>
      <span class=hint>{{r.bloc}}</span>
    </div>
  </div>
  <p style="margin:12px 0 6px">
    <b>Confidence: {{(r.conf*100)|round|int}}%</b> · 
    Distance: {{r.d.dist if r.d.dist is not none else 'Unknown (no GPS)'}}{{' m' if r.d.dist is not none}} · 
    Text Similarity: {{(r.d.sim*100)|round|int}}% ({{r.d.sim_method}})
  </p>
  <p class=hint>{{r.d.reasons|join('; ')}}</p>
  <div style="display:flex;gap:8px;margin-top:10px">
    <form method=post action=/staff/dup/{{r.id}}/confirm style="display:inline">
      <input type=hidden name=_csrf value="{{csrf()}}">
      <button class="btn gr" type=submit>Confirm Duplicate</button>
    </form>
    <form method=post action=/staff/dup/{{r.id}}/reject style="display:inline">
      <input type=hidden name=_csrf value="{{csrf()}}">
      <button class="btn ol" type=submit>Reject Suggestion</button>
    </form>
  </div>
</div>
{% else %}
<div class=card>No pending duplicate suggestions awaiting review.</div>
{% endfor %}
{% endblock %}""",

    "cluster": """{% extends 'base' %}{% from 'm' import bd %}{% block body %}
<h1>Manage Cluster {{c.ref}}</h1>
<p class=sub>The primary report is displayed first. Detaching a report splits it into its own independent issue. No citizen reports are deleted.</p>
<div class="card hd">
  <div class=tw>
    <table>
      <tr><th>Reference<th>Description<th>Location<th>Submitted<th>Action</tr>
      {% for m in ms %}
      <tr>
        <td>
          <b>{{m.ref}}</b>
          {% if m.id==c.id %}<br><span class="bd SUBMITTED">Primary</span>{% endif %}
        </td>
        <td>{{m.descr}}</td>
        <td>{{m.loc}}</td>
        <td>{{m.created[:10]}}</td>
        <td>
          {% if m.id!=c.id %}
            <form method=post action=/staff/split/{{m.id}}>
              <input type=hidden name=_csrf value="{{csrf()}}">
              <button class="btn warn sm" type=submit>Split from Cluster</button>
            </form>
          {% else %}
            <span class=hint>Primary Anchor</span>
          {% endif %}
        </td>
      </tr>
      {% endfor %}
    </table>
  </div>
</div>
<a class="btn ol" href=/staff>← Back to Queue</a>
{% endblock %}"""
}
