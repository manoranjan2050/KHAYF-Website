"""Generates the static website (HTML pages, i18n.js, sitemap, manifest) into the repo root.

Run:  python tools/build.py
Edit texts and pages here; do NOT edit the generated *.html by hand.
Set SITE_URL below when the custom domain is ready, then rebuild.
"""
import html
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = "https://manoranjan2050.github.io/KHAYF-Website/"   # change when the domain is added (keep trailing /)
ORG = "Kalinga Humanitarian Aid Youth Federation"
EMAIL = "mtpcode.in@gmail.com"
PLAY = "https://play.google.com/store/apps/details?id=in.khayf.raktabir_donor"
PRIVACY = "https://mtpcode.com/legal/kalinga-raktabir/privacy.html"
TERMS = "https://mtpcode.com/legal/kalinga-raktabir/terms.html"
DELETION = "https://mtpcode.com/legal/kalinga-raktabir/data-deletion.html"
VERSION = "1"  # bump to refresh the service-worker cache

OR = {}  # key -> Odia text (written to assets/js/i18n.js)


def x(key, en, od=None):
    """Inline translatable text."""
    if od:
        OR[key] = od
    return f'<span data-i18n="{key}">{en}</span>'


def reg(key, en, od):
    OR[key] = od
    return en


def ph(key, en, od):
    OR[key] = od
    return f'placeholder="{html.escape(en)}" data-i18n-ph="{key}"'


# ------------------------------------------------------------------ layout
NAV = [
    ("index.html", "n_home", "Home", "ମୂଳପୃଷ୍ଠା"),
    ("about.html", "n_about", "About", "ଆମ ବିଷୟରେ"),
    ("camps.html", "n_camps", "Camps", "ଶିବିର"),
    ("updates.html", "n_updates", "Updates", "ଖବର"),
    ("gallery.html", "n_gallery", "Gallery", "ଗ୍ୟାଲେରୀ"),
    ("certificate.html", "n_cert", "Certificate", "ସାର୍ଟିଫିକେଟ୍"),
    ("donate.html", "n_donate", "Donate", "ରକ୍ତଦାନ"),
    ("need-blood.html", "n_need", "Need blood?", "ରକ୍ତ ଦରକାର?"),
    ("contact.html", "n_contact", "Contact", "ଯୋଗାଯୋଗ"),
]


def layout(fname, title, desc, body, extra_head=""):
    nav = "".join(
        f'<a href="{f}"{" aria-current=\"page\"" if f == fname else ""}>{x(k, en, od)}</a>'
        for f, k, en, od in NAV
    )
    url = SITE_URL + ("" if fname == "index.html" else fname)
    ld = {
        "@context": "https://schema.org", "@type": "NGO", "name": ORG,
        "alternateName": "KHAYF", "email": EMAIL,
        "address": {"@type": "PostalAddress", "addressLocality": "Balikuda", "addressRegion": "Odisha", "addressCountry": "IN"},
        "logo": SITE_URL + "assets/img/logo-512.png", "url": SITE_URL,
    }
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#e53935">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="assets/img/favicon.png">
<link rel="apple-touch-icon" href="assets/img/logo-192.png">
<link rel="manifest" href="manifest.webmanifest">
<meta property="og:type" content="website"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}assets/img/og.jpg"><meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="assets/css/style.css?v={VERSION}">
<script type="application/ld+json">{json.dumps(ld)}</script>
{extra_head}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap bar">
  <a class="brand" href="index.html"><img src="assets/img/logo.png" alt="KHAYF logo" width="42" height="42"><span>Kalinga Raktabir<small>{x('brand_sub', 'KHAYF • Balikuda, Odisha', 'KHAYF • ବାଲିକୁଦା, ଓଡ଼ିଶା')}</small></span></a>
  <nav class="nav" id="nav" aria-label="Main">{nav}</nav>
  <div class="tools">
    <button class="icon-btn lang-btn" id="langBtn" aria-label="Language">ଓଡ଼ିଆ</button>
    <button class="icon-btn" id="themeBtn" aria-label="Dark mode">🌙</button>
    <button class="icon-btn burger" id="burger" aria-label="Menu" aria-expanded="false">☰</button>
  </div>
</div></header>
<main id="main">
{body}
</main>
{footer()}
<button class="to-top" aria-label="Back to top">↑</button>
<script src="assets/js/i18n.js?v={VERSION}"></script>
<script src="assets/js/app.js?v={VERSION}"></script>
</body>
</html>
"""


def footer():
    links = "".join(f'<li><a href="{f}">{x(k, en, od)}</a></li>' for f, k, en, od in NAV[:5])
    links2 = "".join(f'<li><a href="{f}">{x(k, en, od)}</a></li>' for f, k, en, od in NAV[5:])
    return f"""<footer class="site-footer"><div class="wrap">
 <div class="foot">
  <div><h4>Kalinga Raktabir</h4><p>{ORG}<br>Balikuda, Odisha, India</p>
   <p>{x('f_tag', 'Donate Blood. Save Lives.', 'ରକ୍ତ ଦାନ କରନ୍ତୁ, ଜୀବନ ବଞ୍ଚାନ୍ତୁ')}</p></div>
  <div><h4>{x('f_explore', 'Explore', 'ଖୋଜନ୍ତୁ')}</h4><ul>{links}</ul></div>
  <div><h4>{x('f_help', 'Help', 'ସହାୟତା')}</h4><ul>{links2}</ul></div>
  <div><h4>{x('f_legal', 'Legal & contact', 'ଆଇନଗତ ଓ ଯୋଗାଯୋଗ')}</h4><ul>
   <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
   <li><a href="{PRIVACY}" target="_blank" rel="noopener">{x('f_priv', 'Privacy policy', 'ଗୋପନୀୟତା ନୀତି')}</a></li>
   <li><a href="{TERMS}" target="_blank" rel="noopener">{x('f_terms', 'Terms of use', 'ବ୍ୟବହାର ସର୍ତ୍ତାବଳୀ')}</a></li>
   <li><a href="{DELETION}" target="_blank" rel="noopener">{x('f_del', 'Data deletion', 'ତଥ୍ୟ ଡିଲିଟ୍')}</a></li></ul></div>
 </div>
 <div class="copy"><span>© <span id="yr"></span> {ORG}</span>
 <span>{x('f_med', 'Information on this site is general, not medical advice. The camp doctor decides.', 'ଏହି ସାଇଟ୍‌ର ସୂଚନା ସାଧାରଣ, ଡାକ୍ତରୀ ପରାମର୍ଶ ନୁହେଁ। ଶିବିର ଡାକ୍ତର ନିଷ୍ପତ୍ତି ନେବେ।')}</span>
 <span>Website by <a href="https://mtpcode.com" target="_blank" rel="noopener">MTP Code</a></span></div>
</div>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script></footer>"""


def head(eyebrow, title_html, lead_html):
    return f"""<section class="page-head"><div class="wrap"><span class="eyebrow">{eyebrow}</span><h1 style="font-size:clamp(2rem,5vw,3.2rem)">{title_html}</h1><p class="lead">{lead_html}</p></div></section>"""


WAVE = '<svg class="wave" viewBox="0 0 1440 120" preserveAspectRatio="none" aria-hidden="true"><path d="M0,64 C240,120 480,0 720,48 C960,96 1200,110 1440,50 L1440,120 L0,120 Z"/></svg>'
PHONES = "".join(
    f'<div class="phone rv d{i}"><img loading="lazy" src="assets/img/shots/{n}.webp" alt="{a}" width="270" height="480"></div>'
    for i, (n, a) in enumerate([("01_next_camp_countdown", "Next camp countdown"), ("03_donor_certificate", "Donor certificate"), ("02_get_your_certificate", "Get your certificate")], 1)
)
STORE = f'<a class="store" href="{PLAY}" target="_blank" rel="noopener" data-play>▶ <span><small>{x("get_on", "GET IT ON", "ଡାଉନଲୋଡ୍")}</small>Google Play</span></a>'

# ------------------------------------------------------------------ JS-side strings
for k, en, od in [
    ("t_directions", "Directions", "ରାସ୍ତା"), ("t_addcal", "Add to calendar", "କ୍ୟାଲେଣ୍ଡରରେ ଯୋଡ଼ନ୍ତୁ"),
    ("t_nocamps", "No camp announced yet. Please check back soon!", "ଏପର୍ଯ୍ୟନ୍ତ କୌଣସି ଶିବିର ଘୋଷଣା ହୋଇନି। ଶୀଘ୍ର ଦେଖନ୍ତୁ!"),
    ("t_nopast", "Past camps will appear here.", "ଅତୀତ ଶିବିର ଏଠାରେ ଦେଖାଯିବ।"),
    ("t_offline", "Could not load live data. Please try again.", "ଲାଇଭ୍ ତଥ୍ୟ ଲୋଡ୍ ହେଲା ନାହିଁ। ପୁଣି ଚେଷ୍ଟା କରନ୍ତୁ।"),
    ("t_pinned", "Pinned", "ଉପରେ ରଖାଯାଇଛି"), ("t_nonews", "No updates yet. Stay tuned!", "ଏପର୍ଯ୍ୟନ୍ତ କୌଣସି ଖବର ନାହିଁ।"),
    ("t_nolinks", "Community links coming soon.", "ସମୁଦାୟ ଲିଙ୍କ୍ ଶୀଘ୍ର ଆସୁଛି।"), ("t_all", "All", "ସବୁ"),
    ("t_badphone", "Enter a 10-digit mobile number.", "୧୦ ଅଙ୍କର ମୋବାଇଲ୍ ନମ୍ବର ଦିଅନ୍ତୁ।"),
    ("t_proofreq", "Enter your certificate number or last donation date.", "ସାର୍ଟିଫିକେଟ୍ ନମ୍ବର ବା ଶେଷ ଦାନ ତାରିଖ ଦିଅନ୍ତୁ।"),
    ("t_toomany", "Too many tries. Please wait a while.", "ବହୁତ ଥର ଚେଷ୍ଟା। କିଛି ସମୟ ଅପେକ୍ଷା କରନ୍ତୁ।"),
    ("t_wrongcap", "Wrong answer, try the new question.", "ଭୁଲ୍ ଉତ୍ତର, ନୂଆ ପ୍ରଶ୍ନ ଚେଷ୍ଟା କରନ୍ତୁ।"),
    ("t_notfound", "No certificate found. Please check the details or ask the camp team.", "ସାର୍ଟିଫିକେଟ୍ ମିଳିଲା ନାହିଁ। ବିବରଣୀ ଯାଞ୍ଚ କରନ୍ତୁ ବା ଶିବିର ଟିମ୍‌କୁ ପଚାରନ୍ତୁ।"),
    ("t_hello", "Hello", "ନମସ୍କାର"), ("t_donations", "donation(s)", "ଦାନ"),
    ("t_getimg", "To download or share the certificate image, open it in our app.", "ସାର୍ଟିଫିକେଟ୍ ଛବି ଡାଉନଲୋଡ୍ ବା ଶେୟାର କରିବାକୁ ଆମ ଆପ୍‌ରେ ଖୋଲନ୍ତୁ।"),
    ("t_genuine", "Genuine certificate", "ପ୍ରକୃତ ସାର୍ଟିଫିକେଟ୍"),
    ("t_tampered", "INVALID – the certificate was altered", "ଅବୈଧ – ସାର୍ଟିଫିକେଟ୍ ବଦଳାଯାଇଛି"),
    ("t_notours", "This is not a Raktabir certificate", "ଏହା ରକ୍ତବୀର ସାର୍ଟିଫିକେଟ୍ ନୁହେଁ"),
    ("t_cando", "You can donate again now!", "ଆପଣ ବର୍ତ୍ତମାନ ପୁଣି ଦାନ କରିପାରିବେ!"),
    ("t_nextdate", "You can donate again on", "ଆପଣ ପୁଣି ଦାନ କରିପାରିବେ"), ("t_copied", "Copied!", "କପି ହେଲା!"),
]:
    reg(k, en, od)

# ------------------------------------------------------------------ pages
PAGES = {}


def faq_items(n=7):
    qa = [
        ("Who can donate?", "କିଏ ଦାନ କରିପାରିବ?", "Healthy people aged 18 to 65 who weigh at least 45 kg and have enough haemoglobin (about 12.5 g/dL or more).", "୧୮ ରୁ ୬୫ ବର୍ଷ ବୟସର, ଅତିକମରେ ୪୫ କେଜି ଓଜନର ଓ ଯଥେଷ୍ଟ ହିମୋଗ୍ଲୋବିନ୍ (ପ୍ରାୟ ୧୨.୫ g/dL ବା ଅଧିକ) ଥିବା ସୁସ୍ଥ ବ୍ୟକ୍ତି।"),
        ("How often can I donate?", "କେତେଦିନରେ ଥରେ ଦାନ କରିହେବ?", "Men can donate every 90 days and women every 120 days.", "ପୁରୁଷ ପ୍ରତି ୯୦ ଦିନରେ ଓ ମହିଳା ପ୍ରତି ୧୨୦ ଦିନରେ ଥରେ ଦାନ କରିପାରିବେ।"),
        ("When should I not donate?", "କେବେ ଦାନ କରିବେ ନାହିଁ?", "If you have fever, cold or infection, take antibiotics, are pregnant or breastfeeding, had a tattoo or surgery in the last 6 months, or drank alcohol in the last 24 hours. The camp doctor decides.", "ଜ୍ୱର, ଥଣ୍ଡା ବା ସଂକ୍ରମଣ ଥିଲେ, ଆଣ୍ଟିବାୟୋଟିକ୍ ଖାଉଥିଲେ, ଗର୍ଭବତୀ ବା ସ୍ତନ୍ୟପାନ କରାଉଥିଲେ, ଗତ ୬ ମାସରେ ଟାଟୁ ବା ଅପରେସନ୍ ହୋଇଥିଲେ, ବା ଗତ ୨୪ ଘଣ୍ଟାରେ ମଦ୍ୟପାନ କରିଥିଲେ ଦାନ କରନ୍ତୁ ନାହିଁ। ଶିବିର ଡାକ୍ତର ନିଷ୍ପତ୍ତି ନେବେ।"),
        ("What should I do before donating?", "ଦାନ ପୂର୍ବରୁ କଣ କରିବେ?", "Sleep well, eat a proper meal, drink plenty of water and carry a photo ID or your earlier certificate.", "ଭଲ ଭାବେ ଶୋଇବେ, ଠିକ୍ ଭାବେ ଖାଇବେ, ଯଥେଷ୍ଟ ପାଣି ପିଇବେ ଓ ପରିଚୟ ପତ୍ର ବା ପୂର୍ବ ସାର୍ଟିଫିକେଟ୍ ସାଙ୍ଗରେ ଆଣିବେ।"),
        ("How long does it take?", "କେତେ ସମୟ ଲାଗେ?", "The blood draw takes about 10 minutes. The whole visit, with the health check and rest, is about 30 to 45 minutes.", "ରକ୍ତ ନେବାକୁ ପ୍ରାୟ ୧୦ ମିନିଟ୍ ଲାଗେ। ସ୍ବାସ୍ଥ୍ୟ ଯାଞ୍ଚ ଓ ବିଶ୍ରାମ ସହ ସମୁଦାୟ ପ୍ରାୟ ୩୦ ରୁ ୪୫ ମିନିଟ୍।"),
        ("What after donating?", "ଦାନ ପରେ କଣ କରିବେ?", "Rest for 10 to 15 minutes, drink fluids, eat the snack, and avoid heavy work or exercise for the rest of the day.", "୧୦ ରୁ ୧୫ ମିନିଟ୍ ବିଶ୍ରାମ ନିଅନ୍ତୁ, ତରଳ ପଦାର୍ଥ ପିଅନ୍ତୁ, ଜଳଖିଆ ଖାଆନ୍ତୁ ଓ ଦିନସାରା ଭାରୀ କାମ ବା ବ୍ୟାୟାମ କରନ୍ତୁ ନାହିଁ।"),
        ("Is it safe?", "ଏହା ସୁରକ୍ଷିତ କି?", "Yes. A new sterile needle and bag are used for every donor, and your body replaces the blood within weeks.", "ହଁ। ପ୍ରତ୍ୟେକ ଦାତା ପାଇଁ ନୂଆ ଜୀବାଣୁମୁକ୍ତ ଛୁଞ୍ଚି ଓ ବ୍ୟାଗ୍ ବ୍ୟବହାର ହୁଏ ଏବଂ ଆପଣଙ୍କ ଶରୀର କିଛି ସପ୍ତାହରେ ରକ୍ତ ପୂରଣ କରିନିଏ।"),
    ]
    out = []
    for i, (q, qo, a, ao) in enumerate(qa[:n], 1):
        out.append(f'<details class="faq rv"{" open" if i == 1 else ""}><summary>{x(f"q{i}", q, qo)}</summary><div>{x(f"a{i}", a, ao)}</div></details>')
    return "".join(out)


# ---- home
drops = ""
PAGES["index.html"] = (
    "Kalinga Raktabir – Blood donation camps, Balikuda, Odisha | KHAYF",
    "Kalinga Humanitarian Aid Youth Federation runs blood donation camps in Balikuda, Odisha. See the next camp, get your donor certificate and download the Kalinga Raktabir app.",
    f"""
<section class="hero"><div class="wrap hero-grid">
 <div>
  <div class="tri" aria-hidden="true"><i></i><i></i><i></i></div>
  <span class="eyebrow">{x('h_eyebrow', 'Kalinga Humanitarian Aid Youth Federation • Balikuda, Odisha', 'କଳିଙ୍ଗ ହ୍ୟୁମାନିଟାରିଆନ୍ ଏଡ୍ ୟୁଥ୍ ଫେଡେରେସନ୍ • ବାଲିକୁଦା, ଓଡ଼ିଶା')}</span>
  <h1>{x('h_t1', 'Donate Blood.', 'ରକ୍ତ ଦାନ କରନ୍ତୁ।')} <span>{x('h_t2', 'Save Lives.', 'ଜୀବନ ବଞ୍ଚାନ୍ତୁ।')}</span></h1>
  <p class="lead">{x('h_lead', 'Every six months our young volunteers run a blood donation camp. Join us, get your instant certificate with a QR code, and be a hero for someone you may never meet.', 'ପ୍ରତି ଛଅ ମାସରେ ଆମ ଯୁବ ସ୍ବେଚ୍ଛାସେବୀ ରକ୍ତଦାନ ଶିବିର କରନ୍ତି। ଆମ ସହ ଯୋଗ ଦିଅନ୍ତୁ, QR କୋଡ୍ ସହ ତୁରନ୍ତ ସାର୍ଟିଫିକେଟ୍ ପାଆନ୍ତୁ ଏବଂ ଏମିତି କାହା ପାଇଁ ବୀର ହୁଅନ୍ତୁ ଯାହାଙ୍କୁ ଆପଣ କେବେ ଦେଖିନାହାନ୍ତି।')}</p>
  <div class="btn-row">{STORE}<a class="btn ghost" href="#camps">{x('h_b2', 'See next camp', 'ପରବର୍ତ୍ତୀ ଶିବିର ଦେଖନ୍ତୁ')}</a><a class="btn ghost" href="need-blood.html">🆘 {x('h_b3', 'Need blood?', 'ରକ୍ତ ଦରକାର?')}</a></div>
 </div>
 <div class="hero-art" aria-hidden="false">
  <span class="ring"></span><span class="ring r2"></span>
  <img class="big-drop" src="assets/img/drop.svg" alt="Blood drop" width="300" height="390">
  <div class="cd-card" id="cdCard" style="display:none"><small>{x('cd_next', 'Next camp starts in', 'ପରବର୍ତ୍ତୀ ଶିବିର ଆରମ୍ଭ ହେବାକୁ')}</small><b class="t" id="cdTitle"></b><div class="note" id="cdPlace" style="margin-bottom:8px"></div>
   <div class="cd"><div><strong id="cdD">0</strong><span>{x('cd_d', 'DAYS', 'ଦିନ')}</span></div><div><strong id="cdH">00</strong><span>{x('cd_h', 'HRS', 'ଘଣ୍ଟା')}</span></div><div><strong id="cdM">00</strong><span>{x('cd_m', 'MIN', 'ମିନିଟ୍')}</span></div><div><strong id="cdS">00</strong><span>{x('cd_s', 'SEC', 'ସେକେଣ୍ଡ')}</span></div></div></div>
 </div>
</div>{WAVE}</section>

<section class="section" style="padding-top:20px"><div class="wrap center">
 <p class="lead rv">{x('h_groups', 'Every blood group is needed. Which one are you?', 'ପ୍ରତ୍ୟେକ ରକ୍ତ ଗ୍ରୁପ୍ ଦରକାର। ଆପଣଙ୍କର କେଉଁଟି?')}</p>
 <div class="groups rv d1"><b>A+</b><b>A−</b><b>B+</b><b>B−</b><b>AB+</b><b>AB−</b><b>O+</b><b>O−</b></div>
</div></section>

<section class="section" style="padding-top:0"><div class="wrap" id="statsBox">
 <div class="center"><span class="eyebrow">{x('s_eb', 'Our impact', 'ଆମ ପ୍ରଭାବ')}</span><h2>{x('s_t', 'Together we have given', 'ଆମେ ମିଳିମିଶି ଦେଇଛୁ')}</h2></div>
 <div class="stats" style="margin-top:22px">
  <div class="stat rv"><b id="sDonors" data-count="0" data-plus="1">0</b><span>{x('s_d', 'Donors', 'ଦାତା')}</span></div>
  <div class="stat rv d1"><b id="sUnits" data-count="0" data-plus="1">0</b><span>{x('s_u', 'Donations', 'ରକ୍ତଦାନ')}</span></div>
  <div class="stat rv d2"><b id="sCamps" data-count="0">0</b><span>{x('s_c', 'Camps', 'ଶିବିର')}</span></div>
  <div class="stat rv d3"><b id="sYears" data-count="0">0</b><span>{x('s_y', 'Years of service', 'ବର୍ଷର ସେବା')}</span></div>
 </div>
</div></section>

<section class="section" id="how"><div class="wrap">
 <div class="center"><span class="eyebrow">{x('hw_eb', 'How it works', 'ଏହା କିପରି ଚାଲେ')}</span><h2>{x('hw_t', 'Three simple steps', 'ତିନୋଟି ସହଜ ପଦକ୍ଷେପ')}</h2></div>
 <div class="grid g3" style="margin-top:26px">
  <div class="card hover rv"><div class="step-n">1</div><h3>{x('hw1', 'Join a camp', 'ଶିବିରରେ ଯୋଗ ଦିଅନ୍ତୁ')}</h3><p>{x('hw1d', 'Come to our camp. A doctor checks your health and a volunteer registers you in minutes.', 'ଆମ ଶିବିରକୁ ଆସନ୍ତୁ। ଡାକ୍ତର ଆପଣଙ୍କ ସ୍ବାସ୍ଥ୍ୟ ଯାଞ୍ଚ କରନ୍ତି ଓ ସ୍ବେଚ୍ଛାସେବୀ ମିନିଟ୍‌ରେ ପଞ୍ଜୀକରଣ କରନ୍ତି।')}</p></div>
  <div class="card hover rv d1"><div class="step-n">2</div><h3>{x('hw2', 'Donate & get your certificate', 'ଦାନ କରନ୍ତୁ ଓ ସାର୍ଟିଫିକେଟ୍ ପାଆନ୍ତୁ')}</h3><p>{x('hw2d', 'Donate in about ten minutes and receive a beautiful certificate with your photo, blood group and a QR code that proves it is genuine.', 'ପ୍ରାୟ ଦଶ ମିନିଟ୍‌ରେ ଦାନ କରନ୍ତୁ ଏବଂ ଆପଣଙ୍କ ଫଟୋ, ରକ୍ତ ଗ୍ରୁପ୍ ଓ ପ୍ରକୃତ ବୋଲି ପ୍ରମାଣ କରୁଥିବା QR କୋଡ୍ ସହ ସୁନ୍ଦର ସାର୍ଟିଫିକେଟ୍ ପାଆନ୍ତୁ।')}</p></div>
  <div class="card hover rv d2"><div class="step-n">3</div><h3>{x('hw3', 'Stay connected', 'ଯୋଡ଼ି ହୋଇ ରହନ୍ତୁ')}</h3><p>{x('hw3d', 'Use our app for camp alerts, your certificates, and a reminder of when you can donate again.', 'ଶିବିର ଆଲର୍ଟ, ଆପଣଙ୍କ ସାର୍ଟିଫିକେଟ୍ ଓ ପୁଣି କେବେ ଦାନ କରିପାରିବେ ତାହାର ସ୍ମରଣ ପାଇଁ ଆମ ଆପ୍ ବ୍ୟବହାର କରନ୍ତୁ।')}</p></div>
 </div>
</div></section>

<section class="section" id="camps" style="background:linear-gradient(180deg,transparent,var(--red-l) 40%,transparent)"><div class="wrap">
 <div class="center"><span class="eyebrow">{x('c_eb', 'Upcoming', 'ଆଗାମୀ')}</span><h2>{x('c_t', 'Blood donation camps', 'ରକ୍ତଦାନ ଶିବିର')}</h2></div>
 <div class="grid g2" id="campsList" data-limit="3" style="margin-top:26px"><div class="empty" style="grid-column:1/-1">…</div></div>
 <p class="center" style="margin-top:22px"><a class="btn ghost small" href="camps.html">{x('c_all', 'All camps', 'ସମସ୍ତ ଶିବିର')} →</a></p>
</div></section>

<section class="section"><div class="wrap">
 <div class="center"><span class="eyebrow">{x('u_eb', 'Latest', 'ନୂତନ')}</span><h2>{x('u_t', 'News & updates', 'ଖବର ଓ ଅପଡେଟ୍')}</h2></div>
 <div class="grid g3" id="newsList" data-limit="3" style="margin-top:26px"><div class="empty" style="grid-column:1/-1">…</div></div>
 <p class="center" style="margin-top:22px"><a class="btn ghost small" href="updates.html">{x('u_all', 'All updates', 'ସମସ୍ତ ଖବର')} →</a></p>
</div></section>

<section class="section"><div class="wrap">
 <div class="center"><span class="eyebrow">{x('w_eb', 'Why donate', 'କାହିଁକି ଦାନ')}</span><h2>{x('w_t', 'One donation. Many lives.', 'ଗୋଟିଏ ଦାନ। ଅନେକ ଜୀବନ।')}</h2></div>
 <div class="grid g3" style="margin-top:26px">
  <div class="card hover rv"><div class="ico">🩸</div><h3>{x('w1', 'Saves up to 3 lives', 'ଏକ ଦାନରେ ୩ ଜୀବନ ପର୍ଯ୍ୟନ୍ତ')}</h3><p>{x('w1d', 'One unit of blood is separated into parts that can help up to three different patients.', 'ଏକ ୟୁନିଟ୍ ରକ୍ତକୁ ଅଂଶ ଅଂଶ କରି ତିନିଜଣ ପର୍ଯ୍ୟନ୍ତ ଭିନ୍ନ ରୋଗୀଙ୍କୁ ସାହାଯ୍ୟ କରାଯାଏ।')}</p></div>
  <div class="card hover rv d1"><div class="ico">🩺</div><h3>{x('w2', 'Free health check', 'ମାଗଣା ସ୍ବାସ୍ଥ୍ୟ ଯାଞ୍ଚ')}</h3><p>{x('w2d', 'Every donor is checked by a doctor first: weight, haemoglobin, blood pressure and pulse.', 'ପ୍ରତ୍ୟେକ ଦାତାଙ୍କୁ ଡାକ୍ତର ପ୍ରଥମେ ଯାଞ୍ଚ କରନ୍ତି: ଓଜନ, ହିମୋଗ୍ଲୋବିନ୍, ରକ୍ତଚାପ ଓ ନାଡ଼ି।')}</p></div>
  <div class="card hover rv d2"><div class="ico">🏅</div><h3>{x('w3', 'Certificate & badges', 'ସାର୍ଟିଫିକେଟ୍ ଓ ବ୍ୟାଜ୍')}</h3><p>{x('w3d', 'Get an instant certificate, share it on social media and earn milestone badges as you keep donating.', 'ତୁରନ୍ତ ସାର୍ଟିଫିକେଟ୍ ପାଆନ୍ତୁ, ସୋସିଆଲ ମିଡିଆରେ ଶେୟାର କରନ୍ତୁ ଏବଂ ଦାନ ଜାରି ରଖି ମାଇଲଖୁଣ୍ଟ ବ୍ୟାଜ୍ ଜିତନ୍ତୁ।')}</p></div>
 </div>
 <div class="center" style="margin-top:34px"><a class="btn" href="donate.html">{x('w_more', 'Who can donate?', 'କିଏ ଦାନ କରିପାରିବ?')}</a></div>
</div></section>

<section class="section"><div class="wrap">
 <div class="app-band rv">
  <div><span class="eyebrow" style="color:#ffd7d3">{x('a_eb', 'Free app', 'ମାଗଣା ଆପ୍')}</span>
   <h2>{x('a_t', 'Kalinga Raktabir on your phone', 'ଆପଣଙ୍କ ଫୋନ୍‌ରେ କଳିଙ୍ଗ ରକ୍ତବୀର')}</h2>
   <p class="lead">{x('a_d', 'See the next camp with a live countdown, get alerts, read notices and get your donation certificate. English and Odia. No ads.', 'ଲାଇଭ୍ କାଉଣ୍ଟଡାଉନ୍ ସହ ପରବର୍ତ୍ତୀ ଶିବିର ଦେଖନ୍ତୁ, ଆଲର୍ଟ ପାଆନ୍ତୁ, ବିଜ୍ଞପ୍ତି ପଢ଼ନ୍ତୁ ଓ ଦାନ ସାର୍ଟିଫିକେଟ୍ ପାଆନ୍ତୁ। ଇଂରାଜୀ ଓ ଓଡ଼ିଆ। କୌଣସି ବିଜ୍ଞାପନ ନାହିଁ।')}</p>
   <div class="btn-row">{STORE}<a class="btn ghost" style="color:#fff!important;border-color:#fff" href="certificate.html">{x('a_b2', 'Get certificate on web', 'ୱେବ୍‌ରେ ସାର୍ଟିଫିକେଟ୍ ପାଆନ୍ତୁ')}</a></div></div>
  <div class="phones">{PHONES}</div>
 </div>
</div></section>

<section class="section" style="padding-top:20px"><div class="wrap center">
 <span class="eyebrow">{x('j_eb', 'Join our community', 'ଆମ ସମୁଦାୟରେ ଯୋଗ ଦିଅନ୍ତୁ')}</span><h2>{x('j_t', 'Be part of the family', 'ପରିବାରର ଅଂଶ ହୁଅନ୍ତୁ')}</h2>
 <p class="lead">{x('j_d', 'Camp news, urgent blood requests and volunteer calls reach our WhatsApp and Telegram groups first.', 'ଶିବିର ଖବର, ଜରୁରୀ ରକ୍ତ ଅନୁରୋଧ ଓ ସ୍ବେଚ୍ଛାସେବୀ ଆହ୍ୱାନ ପ୍ରଥମେ ଆମ ହ୍ୱାଟସଆପ୍ ଓ ଟେଲିଗ୍ରାମ୍ ଗ୍ରୁପ୍‌ରେ ପହଞ୍ଚେ।')}</p>
 <div class="btn-row js-links" style="justify-content:center"></div>
</div></section>
""",
)

# ---- about
PAGES["about.html"] = (
    "About us – Kalinga Humanitarian Aid Youth Federation (KHAYF)",
    "KHAYF is a youth group from Balikuda, Odisha that organises blood donation camps every six months.",
    head(x('ab_eb', 'About us', 'ଆମ ବିଷୟରେ'), x('ab_t', 'Young people. Big heart.', 'ଯୁବକ। ବଡ଼ ହୃଦୟ।'), x('ab_l', f'{ORG} (KHAYF) is a youth group from Balikuda, Odisha. Our volunteers organise blood donation camps every six months so that hospitals and patients in our region have blood when they need it.', 'କଳିଙ୍ଗ ହ୍ୟୁମାନିଟାରିଆନ୍ ଏଡ୍ ୟୁଥ୍ ଫେଡେରେସନ୍ (KHAYF) ବାଲିକୁଦା, ଓଡ଼ିଶାର ଏକ ଯୁବ ସଂଗଠନ। ଆମ ସ୍ବେଚ୍ଛାସେବୀ ପ୍ରତି ଛଅ ମାସରେ ରକ୍ତଦାନ ଶିବିର କରନ୍ତି ଯାହାଦ୍ୱାରା ଆମ ଅଞ୍ଚଳର ଡାକ୍ତରଖାନା ଓ ରୋଗୀଙ୍କୁ ଦରକାର ବେଳେ ରକ୍ତ ମିଳିବ।'))
    + f"""
<section class="section"><div class="wrap">
 <div class="grid g3">
  <div class="card hover rv"><div class="ico">🎯</div><h3>{x('ab1', 'Our mission', 'ଆମ ଲକ୍ଷ୍ୟ')}</h3><p>{x('ab1d', 'Make voluntary blood donation a habit in every village around us, and make sure no patient waits for blood.', 'ଆମ ଆଖପାଖ ପ୍ରତ୍ୟେକ ଗାଁରେ ସ୍ବେଚ୍ଛାକୃତ ରକ୍ତଦାନକୁ ଅଭ୍ୟାସ କରିବା ଏବଂ କୌଣସି ରୋଗୀ ରକ୍ତ ପାଇଁ ଅପେକ୍ଷା ନକରୁ ଏହା ସୁନିଶ୍ଚିତ କରିବା।')}</p></div>
  <div class="card hover rv d1"><div class="ico">🩸</div><h3>{x('ab2', 'What we do', 'ଆମେ କଣ କରୁ')}</h3><p>{x('ab2d', 'Blood donation camps every six months, an emergency donor network, awareness drives and recognition for our donors.', 'ପ୍ରତି ଛଅ ମାସରେ ରକ୍ତଦାନ ଶିବିର, ଜରୁରୀ ଦାତା ନେଟୱାର୍କ, ସଚେତନତା ଅଭିଯାନ ଓ ଦାତାଙ୍କୁ ସମ୍ମାନ।')}</p></div>
  <div class="card hover rv d2"><div class="ico">📱</div><h3>{x('ab3', 'Our own app', 'ଆମର ନିଜ ଆପ୍')}</h3><p>{x('ab3d', 'We built the Kalinga Raktabir app so donors get instant certificates with QR codes, camp alerts and a reminder for the next donation.', 'ଦାତାମାନେ QR କୋଡ୍ ସହ ତୁରନ୍ତ ସାର୍ଟିଫିକେଟ୍, ଶିବିର ଆଲର୍ଟ ଓ ପରବର୍ତ୍ତୀ ଦାନ ସ୍ମରଣ ପାଇବାକୁ ଆମେ କଳିଙ୍ଗ ରକ୍ତବୀର ଆପ୍ ବନାଇଛୁ।')}</p></div>
 </div>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap">
 <div class="center"><span class="eyebrow">{x('tm_eb', 'The people', 'ଲୋକମାନେ')}</span><h2>{x('tm_t', 'Our team', 'ଆମ ଟିମ୍')}</h2></div>
 <div class="grid g3" id="team" style="margin-top:24px"></div>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap center">
 <h2>{x('ab_cta', 'Want to help?', 'ସାହାଯ୍ୟ କରିବାକୁ ଚାହୁଁଛନ୍ତି?')}</h2>
 <p class="lead">{x('ab_cta_d', 'Donate blood, volunteer at a camp or spread the word. Every hand matters.', 'ରକ୍ତଦାନ କରନ୍ତୁ, ଶିବିରରେ ସ୍ବେଚ୍ଛାସେବୀ ହୁଅନ୍ତୁ ବା ଖବର ବାଣ୍ଟନ୍ତୁ। ପ୍ରତ୍ୟେକ ହାତ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ।')}</p>
 <div class="btn-row" style="justify-content:center"><a class="btn" href="contact.html">{x('ab_b1', 'Get in touch', 'ଯୋଗାଯୋଗ କରନ୍ତୁ')}</a>{STORE}</div>
</div></section>
<script>fetch('data/team.json').then(r=>r.json()).then(t=>{{var b=document.getElementById('team');var m=(t.members||[]);if(!m.length){{b.closest('section').style.display='none';return}}b.innerHTML=m.map(p=>'<div class="card hover center"><img src="'+(p.photo||'assets/img/logo-192.png')+'" alt="" style="width:110px;height:110px;border-radius:50%;object-fit:cover;margin:0 auto 12px;background:#fff"><h3>'+p.name+'</h3><p class="note">'+(p.role||'')+'</p></div>').join('')}}).catch(()=>{{document.getElementById('team').closest('section').style.display='none'}})</script>
""",
)

# ---- camps
PAGES["camps.html"] = (
    "Blood donation camps – Kalinga Raktabir",
    "Upcoming and past blood donation camps of Kalinga Humanitarian Aid Youth Federation in Balikuda, Odisha.",
    head(x('cp_eb', 'Camps', 'ଶିବିର'), x('cp_t', 'Blood donation camps', 'ରକ୍ତଦାନ ଶିବିର'), x('cp_l', 'Dates, places and times are posted live by our volunteers. Add a camp to your calendar so you never miss it.', 'ତାରିଖ, ସ୍ଥାନ ଓ ସମୟ ଆମ ସ୍ବେଚ୍ଛାସେବୀ ଲାଇଭ୍ ପୋଷ୍ଟ କରନ୍ତି। ଶିବିରକୁ କ୍ୟାଲେଣ୍ଡରରେ ଯୋଡ଼ନ୍ତୁ ଯେପରି ଆପଣ ଭୁଲିବେ ନାହିଁ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap">
 <h2>{x('cp_up', 'Upcoming', 'ଆଗାମୀ')}</h2>
 <div class="grid g2" id="campsList" style="margin-bottom:46px"><div class="empty" style="grid-column:1/-1">…</div></div>
 <h2>{x('cp_past', 'Past camps', 'ଅତୀତ ଶିବିର')}</h2>
 <div class="grid g2" id="pastCamps"></div>
</div></section>""",
)

# ---- updates
PAGES["updates.html"] = (
    "News & updates – Kalinga Raktabir",
    "Latest notices, camp reports and news from Kalinga Humanitarian Aid Youth Federation.",
    head(x('up_eb', 'Updates', 'ଖବର'), x('up_t', 'News & updates', 'ଖବର ଓ ଅପଡେଟ୍'), x('up_l', 'Notices posted from our app appear here automatically, together with camp reports and stories.', 'ଆମ ଆପ୍‌ରୁ ପୋଷ୍ଟ ହେଉଥିବା ବିଜ୍ଞପ୍ତି ଏଠାରେ ସ୍ବୟଂ ଦେଖାଯାଏ, ଶିବିର ରିପୋର୍ଟ ଓ କାହାଣୀ ସହ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap">
 <div class="grid g2" id="newsList"><div class="empty" style="grid-column:1/-1">…</div></div>
</div></section>""",
)

# ---- gallery
shots = "".join(
    f'<figure data-static><img loading="lazy" src="assets/img/shots/{n}.webp" alt="{a}" width="540" height="960"><figcaption>{a}</figcaption></figure>'
    for n, a in [("01_next_camp_countdown", "Next camp with live countdown"), ("02_get_your_certificate", "Get your certificate"), ("03_donor_certificate", "Donor certificate with QR code"),
                 ("04_tiranga_theme", "Tiranga certificate theme"), ("05_alerts", "Camp and notice alerts"), ("06_english_and_odia", "English and Odia"), ("07_about_privacy", "About and privacy")]
)
PAGES["gallery.html"] = (
    "Gallery – Kalinga Raktabir blood donation camps",
    "Photos from the blood donation camps of Kalinga Humanitarian Aid Youth Federation and screenshots of the Kalinga Raktabir app.",
    head(x('g_eb', 'Gallery', 'ଗ୍ୟାଲେରୀ'), x('g_t', 'Moments that matter', 'ମହତ୍ତ୍ୱପୂର୍ଣ୍ଣ ମୁହୂର୍ତ୍ତ'), x('g_l', 'Photos from our camps and the people who make them happen. Tap a photo to view it full screen.', 'ଆମ ଶିବିର ଓ ଏହାକୁ ସମ୍ଭବ କରୁଥିବା ଲୋକଙ୍କ ଫଟୋ। ପୂରା ପରଦାରେ ଦେଖିବାକୁ ଫଟୋ ଟାପ୍ କରନ୍ତୁ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap">
 <div class="chips" id="galChips"></div>
 <div class="masonry" id="gallery"></div>
 <div class="empty" id="galEmpty" style="display:none">📷 {x('g_empty', 'Camp photos are coming soon. Check back after our next camp!', 'ଶିବିର ଫଟୋ ଶୀଘ୍ର ଆସୁଛି। ପରବର୍ତ୍ତୀ ଶିବିର ପରେ ପୁଣି ଦେଖନ୍ତୁ!')}</div>
 <div class="center" style="margin:60px 0 24px"><span class="eyebrow">{x('g_app', 'The app', 'ଆପ୍')}</span><h2>{x('g_app_t', 'Kalinga Raktabir app screens', 'କଳିଙ୍ଗ ରକ୍ତବୀର ଆପ୍ ସ୍କ୍ରିନ୍')}</h2></div>
 <div class="masonry" id="shots">{shots}</div>
</div></section>
<div class="lightbox" id="lightbox" role="dialog" aria-label="Photo viewer"><button class="lb-x" aria-label="Close">✕</button><button class="lb-btn lb-prev" aria-label="Previous">‹</button><img id="lbImg" alt=""><p id="lbCap"></p><button class="lb-btn lb-next" aria-label="Next">›</button></div>
""",
)

# ---- certificate
PAGES["certificate.html"] = (
    "Get or verify your donor certificate – Kalinga Raktabir",
    "Find your blood donation certificates with your mobile number, or verify that a Kalinga Raktabir certificate is genuine.",
    head(x('ce_eb', 'Certificate', 'ସାର୍ଟିଫିକେଟ୍'), x('ce_t', 'Your donor certificate', 'ଆପଣଙ୍କ ଦାତା ସାର୍ଟିଫିକେଟ୍'), x('ce_l', 'Find your certificates with your mobile number, or check that a certificate is genuine.', 'ଆପଣଙ୍କ ମୋବାଇଲ୍ ନମ୍ବରରେ ସାର୍ଟିଫିକେଟ୍ ଖୋଜନ୍ତୁ, ବା ଏକ ସାର୍ଟିଫିକେଟ୍ ପ୍ରକୃତ କି ନୁହେଁ ଯାଞ୍ଚ କରନ୍ତୁ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap" style="max-width:760px">
 <div class="tabs"><button class="tab on" data-tab="find">{x('ce_tab1', 'Get my certificate', 'ମୋ ସାର୍ଟିଫିକେଟ୍')}</button><button class="tab" data-tab="verify">{x('ce_tab2', 'Verify a certificate', 'ସାର୍ଟିଫିକେଟ୍ ଯାଞ୍ଚ')}</button></div>
 <div class="panel card" id="p-find">
  <form id="lookupForm" autocomplete="off">
   <label class="f">{x('ce_ph', 'Mobile number', 'ମୋବାଇଲ୍ ନମ୍ବର')}<input class="fi" name="phone" inputmode="numeric" maxlength="14" {ph('ce_ph_p', '10-digit number registered at the camp', 'ଶିବିରରେ ପଞ୍ଜୀକୃତ ୧୦ ଅଙ୍କର ନମ୍ବର')} required></label>
   <label class="f">{x('ce_pf', 'Certificate number OR last donation date', 'ସାର୍ଟିଫିକେଟ୍ ନମ୍ବର ବା ଶେଷ ଦାନ ତାରିଖ')}<input class="fi" name="proof" {ph('ce_pf_p', 'e.g. KR-2026-A1B2C3 or 25-11-2026', 'ଯଥା KR-2026-A1B2C3 ବା 25-11-2026')} required></label>
   <div class="captcha"><b id="capQ">…</b><input class="fi" name="answer" inputmode="numeric" maxlength="3" style="max-width:110px;margin:0" {ph('ce_ans', 'Answer', 'ଉତ୍ତର')} required><button type="button" class="icon-btn" id="capNew" aria-label="New question">↻</button></div>
   <button class="btn" type="submit">{x('ce_find', 'Find my certificates', 'ମୋ ସାର୍ଟିଫିକେଟ୍ ଖୋଜନ୍ତୁ')}</button>
   <p class="note" style="margin-top:12px">🔒 {x('ce_priv', 'Your number is only used to find your certificates and is never stored by this website. To see more details or share the certificate image, use our app.', 'ଆପଣଙ୍କ ନମ୍ବର କେବଳ ସାର୍ଟିଫିକେଟ୍ ଖୋଜିବା ପାଇଁ ବ୍ୟବହୃତ ହୁଏ ଏବଂ ଏହି ୱେବସାଇଟ୍ ଏହାକୁ ସଂରକ୍ଷଣ କରେ ନାହିଁ। ଅଧିକ ବିବରଣୀ ବା ସାର୍ଟିଫିକେଟ୍ ଛବି ଶେୟାର ପାଇଁ ଆମ ଆପ୍ ବ୍ୟବହାର କରନ୍ତୁ।')}</p>
  </form>
  <div class="res" id="lookupRes"></div>
 </div>
 <div class="panel card" id="p-verify" hidden>
  <form id="verifyForm"><label class="f">{x('ve_l', 'Text read from the certificate QR code', 'ସାର୍ଟିଫିକେଟ୍ QR କୋଡ୍‌ରୁ ପଢ଼ାଯାଇଥିବା ଲେଖା')}<textarea class="fi" name="raw" rows="3" {ph('ve_p', 'KR1|KR-2026-…|…', 'KR1|KR-2026-…|…')} required></textarea></label>
   <button class="btn" type="submit">{x('ve_b', 'Verify', 'ଯାଞ୍ଚ କରନ୍ତୁ')}</button>
   <p class="note" style="margin-top:12px">{x('ve_n', 'Scan the QR code with any QR reader, copy the text it shows and paste it here. A genuine certificate is confirmed; an altered one is rejected.', 'ଯେକୌଣସି QR ରିଡରରେ QR କୋଡ୍ ସ୍କାନ୍ କରି ଦେଖାଯାଉଥିବା ଲେଖା କପି କରି ଏଠାରେ ପେଷ୍ଟ କରନ୍ତୁ। ପ୍ରକୃତ ସାର୍ଟିଫିକେଟ୍ ନିଶ୍ଚିତ ହୁଏ; ବଦଳା ଯାଇଥିବାଟି ପ୍ରତ୍ୟାଖ୍ୟାନ ହୁଏ।')}</p></form>
  <div class="res" id="verifyRes"></div>
 </div>
</div></section>""",
)

# ---- donate
COMPAT = [("A+", "A+, AB+"), ("A−", "A+, A−, AB+, AB−"), ("B+", "B+, AB+"), ("B−", "B+, B−, AB+, AB−"),
          ("AB+", "AB+"), ("AB−", "AB+, AB−"), ("O+", "A+, B+, AB+, O+"), ("O−", "Everyone (universal donor)")]
compat_rows = "".join(f"<tr><td><b>{g}</b></td><td>{t}</td></tr>" for g, t in COMPAT)
PAGES["donate.html"] = (
    "Who can donate blood? Eligibility and FAQ – Kalinga Raktabir",
    "Eligibility, how often you can donate, what to do before and after, and which blood groups can give to whom.",
    head(x('d_eb', 'Donate', 'ରକ୍ତଦାନ'), x('d_t', 'Who can donate blood?', 'କିଏ ରକ୍ତଦାନ କରିପାରିବ?'), x('d_l', 'Simple answers before you come to the camp. The doctor at the camp makes the final decision.', 'ଶିବିରକୁ ଆସିବା ପୂର୍ବରୁ ସହଜ ଉତ୍ତର। ଶିବିର ଡାକ୍ତର ଅନ୍ତିମ ନିଷ୍ପତ୍ତି ନେବେ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap grid g2" style="align-items:start">
 <div>{faq_items()}</div>
 <div>
  <div class="card rv"><h3>📅 {x('el_t', 'When can I donate again?', 'ମୁଁ କେବେ ପୁଣି ଦାନ କରିପାରିବି?')}</h3>
   <form id="eligForm"><div class="row2"><label class="f">{x('el_last', 'Last donation date', 'ଶେଷ ଦାନ ତାରିଖ')}<input class="fi" type="date" name="last" required></label>
   <label class="f">{x('el_g', 'Gender', 'ଲିଙ୍ଗ')}<select class="fi" name="gender"><option value="M">{reg('el_m', 'Male', 'ପୁରୁଷ')}</option><option value="F">{reg('el_f', 'Female', 'ମହିଳା')}</option></select></label></div>
   <button class="btn" type="submit">{x('el_b', 'Check', 'ଯାଞ୍ଚ କରନ୍ତୁ')}</button></form><div class="res" id="eligRes"></div></div>
  <div class="card rv" style="margin-top:20px"><h3>🩸 {x('cm_t', 'Who can give to whom?', 'କିଏ କାହାକୁ ଦେଇପାରିବ?')}</h3>
   <table style="width:100%;border-collapse:collapse"><thead><tr style="text-align:left;color:var(--muted)"><th>{x('cm_g', 'Your group', 'ଆପଣଙ୍କ ଗ୍ରୁପ୍')}</th><th>{x('cm_to', 'Can donate to', 'ଦେଇପାରିବେ')}</th></tr></thead><tbody>{compat_rows}</tbody></table></div>
  <div class="card rv" style="margin-top:20px;background:#fff3cd;color:#6b5300"><p style="margin:0">⚠️ {x('d_note', 'This is general information, not medical advice. In an emergency call 108.', 'ଏହା ସାଧାରଣ ସୂଚନା, ଡାକ୍ତରୀ ପରାମର୍ଶ ନୁହେଁ। ଜରୁରୀ ସମୟରେ ୧୦୮ ରେ ଫୋନ୍ କରନ୍ତୁ।')}</p></div>
 </div>
</div></section>""",
)

# ---- need blood
PAGES["need-blood.html"] = (
    "Need blood urgently? – Kalinga Raktabir",
    "Create a clear blood request message and share it with our donor community on WhatsApp.",
    head(x('nb_eb', 'Emergency', 'ଜରୁରୀ'), x('nb_t', 'Need blood urgently?', 'ଜରୁରୀ ରକ୍ତ ଦରକାର?'), x('nb_l', 'Fill in the details, copy the message and post it in our community group so donors can respond quickly.', 'ବିବରଣୀ ଭରନ୍ତୁ, ମେସେଜ୍ କପି କରନ୍ତୁ ଏବଂ ଆମ ସମୁଦାୟ ଗ୍ରୁପ୍‌ରେ ପୋଷ୍ଟ କରନ୍ତୁ ଯେପରି ଦାତାମାନେ ଶୀଘ୍ର ସାଡ଼ା ଦେବେ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap grid g2" style="align-items:start">
 <div class="card"><form id="reqForm">
  <div class="row2"><label class="f">{x('rq_g', 'Blood group needed', 'ଆବଶ୍ୟକ ରକ୍ତ ଗ୍ରୁପ୍')}<select class="fi" name="group">{''.join(f'<option>{g}</option>' for g in ['A+','A-','B+','B-','AB+','AB-','O+','O-'])}</select></label>
  <label class="f">{x('rq_u', 'Units', 'ୟୁନିଟ୍')}<input class="fi" name="units" type="number" min="1" max="20" value="1" required></label></div>
  <label class="f">{x('rq_h', 'Hospital and place', 'ଡାକ୍ତରଖାନା ଓ ସ୍ଥାନ')}<input class="fi" name="hospital" required></label>
  <label class="f">{x('rq_w', 'Needed by (date / time)', 'କେବେ ଦରକାର (ତାରିଖ / ସମୟ)')}<input class="fi" name="when"></label>
  <div class="row2"><label class="f">{x('rq_n', 'Patient / attendant name', 'ରୋଗୀ / ସାଥୀଙ୍କ ନାମ')}<input class="fi" name="name"></label>
  <label class="f">{x('rq_c', 'Contact number', 'ଯୋଗାଯୋଗ ନମ୍ବର')}<input class="fi" name="contact" inputmode="tel" required></label></div>
  <button class="btn" type="submit">{x('rq_b', 'Create message', 'ମେସେଜ୍ ବନାନ୍ତୁ')}</button></form>
  <div id="reqOut" hidden><pre class="msgbox" id="reqMsg"></pre>
   <div class="btn-row"><button class="btn small" id="reqCopy" type="button">📋 {x('rq_copy', 'Copy', 'କପି')}</button><a class="btn small green" id="reqWa" target="_blank" rel="noopener" href="#">💬 {x('rq_wa', 'Share on WhatsApp', 'ହ୍ୱାଟସଆପ୍‌ରେ ଶେୟାର')}</a><a class="btn small ghost js-wa" style="display:none" target="_blank" rel="noopener" href="#">👥 {x('rq_grp', 'Open our community group', 'ଆମ ସମୁଦାୟ ଗ୍ରୁପ୍ ଖୋଲନ୍ତୁ')}</a></div></div>
 </div>
 <div>
  <div class="card rv"><h3>✅ {x('tp_t', 'Tips for a faster response', 'ଶୀଘ୍ର ସାଡ଼ା ପାଇଁ ଟିପ୍ସ')}</h3><ul style="padding-left:20px;margin:0;color:var(--muted)">
   <li>{x('tp1', 'Give the exact hospital, ward and a phone number that will be answered.', 'ଠିକ୍ ଡାକ୍ତରଖାନା, ୱାର୍ଡ ଓ ଉତ୍ତର ଦିଆଯିବା ଫୋନ୍ ନମ୍ବର ଦିଅନ୍ତୁ।')}</li>
   <li>{x('tp2', 'Say how many units and by when.', 'କେତେ ୟୁନିଟ୍ ଓ କେବେ ସୁଦ୍ଧା କୁହନ୍ତୁ।')}</li>
   <li>{x('tp3', 'Ask relatives and friends of the same or a compatible group first.', 'ପ୍ରଥମେ ସମାନ ବା ମେଳ ଖାଉଥିବା ଗ୍ରୁପ୍‌ର ସମ୍ପର୍କୀୟ ଓ ବନ୍ଧୁଙ୍କୁ ପଚାରନ୍ତୁ।')}</li>
   <li>{x('tp4', 'Update the group when the blood is arranged, so donors do not keep calling.', 'ରକ୍ତ ବ୍ୟବସ୍ଥା ହେଲେ ଗ୍ରୁପ୍‌କୁ ଜଣାନ୍ତୁ, ଯେପରି ଦାତାମାନେ ଫୋନ୍ କରିବା ବନ୍ଦ କରିବେ।')}</li></ul></div>
  <div class="card rv" style="margin-top:20px"><h3>🚑 {x('em_t', 'Medical emergency?', 'ଡାକ୍ତରୀ ଜରୁରୀ?')}</h3><p style="margin:0">{x('em_d', 'Call 108 for an ambulance or go to the nearest hospital. Blood banks and hospitals also arrange blood.', 'ଆମ୍ବୁଲାନ୍ସ ପାଇଁ ୧୦୮ ରେ ଫୋନ୍ କରନ୍ତୁ ବା ନିକଟ ଡାକ୍ତରଖାନାକୁ ଯାଆନ୍ତୁ। ବ୍ଲଡ୍ ବ୍ୟାଙ୍କ୍ ଓ ଡାକ୍ତରଖାନା ମଧ୍ୟ ରକ୍ତ ବ୍ୟବସ୍ଥା କରନ୍ତି।')}</p></div>
 </div>
</div></section>""",
)

# ---- contact
PAGES["contact.html"] = (
    "Contact – Kalinga Humanitarian Aid Youth Federation",
    "Contact KHAYF in Balikuda, Odisha: volunteer, organise a camp, or ask a question.",
    head(x('co_eb', 'Contact', 'ଯୋଗାଯୋଗ'), x('co_t', 'Let us talk', 'କଥା ହେବା'), x('co_l', 'Want to volunteer, host a camp in your village or ask a question? Write to us.', 'ସ୍ବେଚ୍ଛାସେବୀ ହେବାକୁ, ଆପଣଙ୍କ ଗାଁରେ ଶିବିର କରିବାକୁ ବା ପ୍ରଶ୍ନ ପଚାରିବାକୁ ଚାହୁଁଛନ୍ତି? ଆମକୁ ଲେଖନ୍ତୁ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap grid g2" style="align-items:start">
 <div class="card"><form id="mailForm">
  <label class="f">{x('mf_n', 'Your name', 'ଆପଣଙ୍କ ନାମ')}<input class="fi" name="name" required></label>
  <label class="f">{x('mf_i', 'I want to', 'ମୁଁ ଚାହୁଁଛି')}<select class="fi" name="topic"><option>{reg('mf_o1', 'Volunteer', 'ସ୍ବେଚ୍ଛାସେବୀ ହେବାକୁ')}</option><option>{reg('mf_o2', 'Host a camp', 'ଶିବିର କରିବାକୁ')}</option><option>{reg('mf_o3', 'Ask a question', 'ପ୍ରଶ୍ନ ପଚାରିବାକୁ')}</option><option>{reg('mf_o4', 'Remove my donor record', 'ମୋ ଦାତା ରେକର୍ଡ ହଟାଇବାକୁ')}</option></select></label>
  <label class="f">{x('mf_m', 'Message', 'ମେସେଜ୍')}<textarea class="fi" name="msg" rows="5" required></textarea></label>
  <button class="btn" type="submit">✉️ {x('mf_b', 'Send by email', 'ଇମେଲ୍‌ରେ ପଠାନ୍ତୁ')}</button>
  <p class="note" style="margin-top:10px">{x('mf_note', 'This opens your email app with the message ready to send.', 'ଏହା ଆପଣଙ୍କ ଇମେଲ୍ ଆପ୍ ଖୋଲେ ଓ ମେସେଜ୍ ପଠାଇବାକୁ ପ୍ରସ୍ତୁତ ରଖେ।')}</p></form></div>
 <div>
  <div class="card rv"><h3>📍 {x('co_a', 'Where we are', 'ଆମେ କେଉଁଠି')}</h3><p>{ORG}<br>Balikuda, Odisha, India</p>
   <a class="btn small ghost" target="_blank" rel="noopener" href="https://www.google.com/maps/search/?api=1&query=Balikuda%2C+Odisha">{x('co_map', 'Open in Maps', 'ମ୍ୟାପ୍‌ରେ ଖୋଲନ୍ତୁ')}</a></div>
  <div class="card rv" style="margin-top:20px"><h3>✉️ Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
   <h3 style="margin-top:14px">💬 {x('co_c', 'Community', 'ସମୁଦାୟ')}</h3><div class="btn-row js-links" style="margin:0"></div></div>
 </div>
</div></section>
<script>document.getElementById('mailForm').addEventListener('submit',function(e){{e.preventDefault();var f=e.target;location.href='mailto:{EMAIL}?subject='+encodeURIComponent('[Website] '+f.topic.value)+'&body='+encodeURIComponent(f.msg.value+'\\n\\n- '+f.name.value)}})</script>""",
)


# ---- volunteer app download (not in the menu, not in the sitemap)
ADMIN_APK = "https://github.com/manoranjan2050/KHAYF-Website/releases/download/admin-v1.9.0/Raktabir-Admin-1.9.0.apk"
PAGES["volunteer-app.html"] = (
    "Raktabir Admin - volunteer app download",
    "Download the Raktabir Admin Android app for KHAYF volunteers.",
    head(x('va_eb', 'For volunteers', 'ସ୍ବେଚ୍ଛାସେବୀଙ୍କ ପାଇଁ'), x('va_t', 'Raktabir Admin app', 'ରକ୍ତବୀର ଆଡମିନ୍ ଆପ୍'), x('va_l', 'The camp tool of Kalinga Humanitarian Aid Youth Federation: register donors, give certificates, check-in and reports. Only for KHAYF volunteers and admins with a login.', 'କଳିଙ୍ଗ ହ୍ୟୁମାନିଟାରିଆନ୍ ଏଡ୍ ୟୁଥ୍ ଫେଡେରେସନ୍‌ର ଶିବିର ଆପ୍: ଦାତା ପଞ୍ଜୀକରଣ, ସାର୍ଟିଫିକେଟ୍, ଚେକ୍-ଇନ୍ ଓ ରିପୋର୍ଟ। କେବଳ ଲଗଇନ୍ ଥିବା KHAYF ସ୍ବେଚ୍ଛାସେବୀ ଓ ଆଡମିନ୍‌ଙ୍କ ପାଇଁ।'))
    + f"""
<section class="section" style="padding-top:30px"><div class="wrap" style="max-width:820px">
 <div class="card center rv">
  <img src="assets/img/logo-192.png" alt="" width="96" height="96" style="margin:0 auto 10px;border-radius:50%">
  <h2 style="margin-bottom:4px">Raktabir Admin <span id="vaVer">1.9.0</span></h2>
  <p class="note">Android • <span id="vaSize">83 MB</span> • {x('va_free', 'free, no ads', 'ମାଗଣା, ବିଜ୍ଞାପନ ନାହିଁ')}</p>
  <div class="btn-row" style="justify-content:center"><a class="btn" id="vaBtn" href="{ADMIN_APK}">⬇️ {x('va_dl', 'Download APK', 'APK ଡାଉନଲୋଡ୍')}</a></div>
  <p class="note" style="margin-top:12px">{x('va_chk', 'File size must be about 83 MB. If your phone shows a smaller size, the download did not finish - download again.', 'ଫାଇଲ୍ ଆକାର ପ୍ରାୟ ୮୩ MB ହେବା ଉଚିତ। ଆପଣଙ୍କ ଫୋନ୍ କମ୍ ଦେଖାଇଲେ ଡାଉନଲୋଡ୍ ସମ୍ପୂର୍ଣ୍ଣ ହୋଇନି - ପୁଣି ଡାଉନଲୋଡ୍ କରନ୍ତୁ।')}</p>
 </div>
 <div class="grid g2" style="margin-top:22px;align-items:start">
  <div class="card rv"><h3>📲 {x('va_s', 'How to install', 'କିପରି ଇନଷ୍ଟଲ୍ କରିବେ')}</h3>
   <ol style="padding-left:20px;color:var(--muted)">
    <li>{x('va_s1', 'Tap Download APK. If Chrome warns about the file, choose "Download anyway".', 'Download APK ଟାପ୍ କରନ୍ତୁ। Chrome ଚେତାବନୀ ଦେଲେ "Download anyway" ବାଛନ୍ତୁ।')}</li>
    <li>{x('va_s2', 'Open the downloaded file and tap Install. If asked, allow "Install unknown apps" for your browser.', 'ଡାଉନଲୋଡ୍ ଫାଇଲ୍ ଖୋଲି Install ଟାପ୍ କରନ୍ତୁ। ପଚାରିଲେ ବ୍ରାଉଜର ପାଇଁ "Install unknown apps" ଅନୁମତି ଦିଅନ୍ତୁ।')}</li>
    <li><b>{x('va_s3', 'Install over the old app - do not uninstall,', 'ପୁରୁଣା ଆପ୍ ଉପରେ ଇନଷ୍ଟଲ୍ କରନ୍ତୁ - ଅନଇନଷ୍ଟଲ୍ କରନ୍ତୁ ନାହିଁ,', )}</b> {x('va_s3b', 'so your data stays.', 'ଯେପରି ଡାଟା ରହିବ।')}</li>
    <li>{x('va_s4', 'Open the app and log in with the email and password your super admin gave you.', 'ଆପ୍ ଖୋଲି ସୁପର ଆଡମିନ୍ ଦେଇଥିବା ଇମେଲ୍ ଓ ପାସୱାର୍ଡରେ ଲଗଇନ୍ କରନ୍ତୁ।')}</li>
   </ol></div>
  <div class="card rv d1"><h3>ℹ️ {x('va_n', 'Good to know', 'ଜାଣିବା ଭଲ')}</h3>
   <ul style="padding-left:20px;color:var(--muted)">
    <li>{x('va_n1', 'Update during no camp, one phone first. Make a backup before updating.', 'ଶିବିର ନଥିବା ବେଳେ ଅପଡେଟ୍ କରନ୍ତୁ, ପ୍ରଥମେ ଗୋଟିଏ ଫୋନ୍‌ରେ। ଅପଡେଟ୍ ପୂର୍ବରୁ ବ୍ୟାକଅପ୍ ନିଅନ୍ତୁ।')}</li>
    <li>{x('va_n2', 'You need internet for the first login; later the app works offline at camps.', 'ପ୍ରଥମ ଲଗଇନ୍‌ରେ ଇଣ୍ଟରନେଟ୍ ଦରକାର; ପରେ ଶିବିରରେ ଅଫଲାଇନ୍ ଚାଲେ।')}</li>
    <li>{x('va_n3', 'No login? Ask a KHAYF super admin. Donors do not need this app - they use Kalinga Raktabir on Google Play.', 'ଲଗଇନ୍ ନାହିଁ? KHAYF ସୁପର ଆଡମିନ୍‌ଙ୍କୁ ପଚାରନ୍ତୁ। ଦାତାଙ୍କୁ ଏହି ଆପ୍ ଦରକାର ନାହିଁ - ସେମାନେ Google Play ରେ କଳିଙ୍ଗ ରକ୍ତବୀର ବ୍ୟବହାର କରନ୍ତି।')}</li>
   </ul>
   <p><a href="https://mtpcode.com/apps/raktabir-admin.html" target="_blank" rel="noopener">{x('va_cl', 'See what is new (changelog)', 'ନୂଆ କଣ ଅଛି ଦେଖନ୍ତୁ (changelog)')}</a></p></div>
 </div>
</div></section>
<section class="section" style="padding-top:0"><div class="wrap" style="max-width:820px">
 <div class="center"><span class="eyebrow">{x('vc_eb', 'Changelog', 'ପରିବର୍ତ୍ତନ ତାଲିକା')}</span><h2>{x('vc_t', 'What changed in every version', 'ପ୍ରତ୍ୟେକ ସଂସ୍କରଣରେ କଣ ବଦଳିଛି')}</h2></div>
 <div id="vaLog" style="margin-top:20px"></div>
</div></section>
<script>fetch('data/admin-changelog.json').then(r=>r.json()).then(l=>{{var b=document.getElementById('vaLog');b.innerHTML=l.map(function(r,i){{return '<details class="faq rv in"'+(i===0?' open':'')+'><summary><span><b>v'+r.version+'</b>'+(i===0?' <span class="tag pin">LATEST</span>':'')+' &middot; '+r.title+'</span><span class="note" style="font-weight:600">'+r.date+'</span></summary><div><ul style="padding-left:18px;margin:0">'+r.notes.map(function(n){{return '<li>'+n.replace(/&/g,'&amp;').replace(/</g,'&lt;')+'</li>'}}).join('')+'</ul></div></details>'}}).join('')}}).catch(function(){{}})</script>
<script>fetch('data/admin-version.json').then(r=>r.json()).then(j=>{{if(j.version)document.getElementById('vaVer').textContent=j.version;if(j.apk)document.getElementById('vaBtn').href=j.apk;if(j.sizeMb)document.getElementById('vaSize').textContent=j.sizeMb+' MB'}}).catch(()=>{{}})</script>""",
)
HIDDEN = {"volunteer-app.html"}  # not in the sitemap

# ------------------------------------------------------------------ write files
def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf8", newline="\n") as f:
        f.write(text)


def main():
    for fname, (title, desc, body) in PAGES.items():
        write(fname, layout(fname, title, desc, body,
              '<meta name="robots" content="noindex">' if fname in HIDDEN else ""))
    write("404.html", layout("404.html", "Page not found – Kalinga Raktabir", "Page not found.",
          f'<section class="section center"><div class="wrap"><img class="big-drop" style="margin:0 auto 20px" src="assets/img/drop.svg" alt="" width="120"><h1>404</h1><p class="lead">{x("e404", "We could not find that page.", "ସେହି ପୃଷ୍ଠା ମିଳିଲା ନାହିଁ।")}</p><a class="btn" href="index.html">{x("e404b", "Go home", "ମୂଳପୃଷ୍ଠାକୁ ଯାଆନ୍ତୁ")}</a></div></section>'))
    write("assets/js/i18n.js", "window.I18N = " + json.dumps(OR, ensure_ascii=False, indent=0) + ";\n")
    urls = "".join(f"<url><loc>{SITE_URL}{'' if f == 'index.html' else f}</loc></url>" for f in PAGES if f not in HIDDEN)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n")
    write("manifest.webmanifest", json.dumps({
        "name": "Kalinga Raktabir", "short_name": "Raktabir", "description": "Blood donation camps of KHAYF, Balikuda, Odisha",
        "start_url": "index.html", "scope": "./", "display": "standalone", "background_color": "#fff7f5", "theme_color": "#e53935",
        "icons": [{"src": "assets/img/logo-192.png", "sizes": "192x192", "type": "image/png"}, {"src": "assets/img/logo-512.png", "sizes": "512x512", "type": "image/png"}],
    }, indent=1))
    files = ["./", "assets/css/style.css", "assets/js/app.js", "assets/js/i18n.js", "assets/img/drop.svg", "assets/img/logo.png"] + [f for f in PAGES]
    write("sw.js", f"""/* Service worker: network first for pages, cached copy when offline. */
const V = 'khayf-v{VERSION}';
const SHELL = {json.dumps(files)};
self.addEventListener('install', e => {{ e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); }});
self.addEventListener('activate', e => {{ e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== V).map(x => caches.delete(x)))).then(() => self.clients.claim())); }});
self.addEventListener('fetch', e => {{
  const r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(res => {{ const cp = res.clone(); caches.open(V).then(c => c.put(r, cp)); return res; }}).catch(() => caches.match(r).then(m => m || caches.match('index.html'))));
}});
""")
    for f in ("data/site.json", "data/news.json", "data/gallery.json", "data/team.json"):
        if not os.path.exists(os.path.join(ROOT, f)):
            write(f, {"data/site.json": '{\n "statsMinDonors": 10\n}\n', "data/news.json": "[]\n", "data/gallery.json": '{\n "items": []\n}\n', "data/team.json": '{\n "members": []\n}\n'}[f])
    write(".nojekyll", "")
    print("built", len(PAGES) + 1, "pages;", len(OR), "translations")


main()
