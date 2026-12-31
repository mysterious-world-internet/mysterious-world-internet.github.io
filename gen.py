import os
from datetime import date

SITE = "Mysterious World of Internet"
MAIL = "shyamchoudhary496@gmail.com"
ORG = "https://mysterious-world-internet.github.io/"
BLOG = "https://mysteriousworldofinternet.blogspot.com/"
YT = "https://www.youtube.com/@Mysteriousworldofinternet"
IG = "https://www.instagram.com/mysteriousworldofinternet/"
LN = "https://www.linkedin.com/company/mysterious-world-of-internet/"
UPDATED = "31 December 2026"
LAST_MOD_ISO = "2026-12-31"
FORM_ENDPOINT = "https://formsubmit.co/" + MAIL
FORM_AJAX = "https://formsubmit.co/ajax/" + MAIL

MONTHS_HI = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून",
             "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June",
             "July", "August", "September", "October", "November", "December"]

POSTS = [
    ("2026-12-31",
     "Credit Card Limit Increase Scam क्या है? कॉल पर CVV और OTP मांगकर Fraud करने का पूरा सच",
     "Credit card limit increase scam: calls that ask for your CVV and OTP",
     "https://mysteriousworldofinternet.blogspot.com/2026/12/credit-card-limit-increase-scam.html"),
    ("2026-12-30", "Digital Gold Scams का सच: फर्जी Gold Trading Apps और Guaranteed Return के जाल से कैसे बचें",
     "Digital gold scams: fake gold trading apps and guaranteed returns",
     "https://mysteriousworldofinternet.blogspot.com/2026/12/digital-gold-scam.html"),
    ("2026-12-29", "पब्लिक Wi-Fi 'ईविल ट्विन', कैप्टिव पोर्टल फिशिंग और मॉडेड 'फाइल शेयर' APK का खतरा: सफर के दौरान कैसे चोरी होता है बैंक डेटा और लॉगिन सेशन!",
     "Public Wi-Fi Evil Twin, captive portal phishing and modded file-share APKs: how bank data and login sessions get stolen on the go",
     "https://mysteriousworldofinternet.blogspot.com/2026/12/public-wifi-evil-twin-fake-file-share-apk.html"),
    ("2026-12-28", "Ghost Tap (NFC Relay Attack) और Fake KYC APKs: बिना कार्ड Touch किए पैसे कटने का सच और बचाव",
     "Ghost Tap (NFC relay attack) and fake KYC APKs: money taken without touching your card, and how to stay safe",
     "https://mysteriousworldofinternet.blogspot.com/2026/12/ghost-tap-fake-kyc-apk.html"),
    ("2026-09-12", "Smart Home का Hidden Cyber Risk: Wi-Fi Router से जुड़े IoT Devices को कैसे सुरक्षित रखें?",
     "Smart home hidden cyber risk: keeping Wi-Fi router and IoT devices safe",
     "https://mysteriousworldofinternet.blogspot.com/2026/09/smart-home-iot-security-wi-fi-router.html"),
    ("2026-09-02", "Social Media Digital Footprint क्या है? आपकी छोटी-छोटी Online Activities से Privacy कैसे खतरे में पड़ सकती है?",
     "What is a social media digital footprint? How small online activities can put your privacy at risk",
     "https://mysteriousworldofinternet.blogspot.com/2026/09/social-media-digital-footprint-privacy.html"),
    ("2026-09-01", "EXIF Data का सच: आपकी Photo में छुपी Location और Personal Information का खतरा",
     "EXIF data: the hidden location and personal information in your photos",
     "https://mysteriousworldofinternet.blogspot.com/2026/09/exif-data-photo-location-privacy.html"),
    ("2026-08-30", "Fake AI Apps और Websites से कैसे बचें? Free AI Tools के नाम पर Data चोरी का खतरा",
     "How to avoid fake AI apps and websites: data theft risk in the name of free AI tools",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/fake-ai-apps-websites-se-kaise-bachen.html"),
    ("2026-08-30", "e-Challan Scam क्या है? Fake Traffic Challan के नाम पर होने वाले Cyber Fraud से कैसे बचें?",
     "What is the e-Challan scam? How to avoid cyber fraud in the name of fake traffic challans",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/e-challan-scam-fake-traffic-challan-se-bachen.html"),
    ("2026-08-28", "QR Code Scam क्या है? QR Code Scan करते समय होने वाले Fraud से कैसे बचें?",
     "What is a QR code scam? How to stay safe from fraud while scanning QR codes",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/qr-code-scam-upi-fraud-se-kaise-bachen.html"),
    ("2026-08-26", "AI Voice Cloning Scam क्या है? Fake Voice Calls को कैसे पहचानें",
     "What is an AI voice cloning scam? How to spot fake voice calls",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/ai-voice-cloning-scam-fake-voice-calls.html"),
    ("2026-08-25", "OTP Scam के 20 आम तरीके और उनसे कैसे बचें",
     "20 common OTP scams and how to avoid them",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/otp-scam-20.html"),
    ("2026-08-24", "Malware क्या है? Types और बचने के तरीके",
     "What is malware? Types and ways to stay safe",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/malware-kya-hai-types-aur-bachne-ke-tarike.html"),
    ("2026-08-23", "Phishing क्या है? Online Fraud से कैसे बचें?",
     "What is phishing? How to avoid online fraud",
     "https://mysteriousworldofinternet.blogspot.com/2026/08/phishing-online-fraud.html"),
]

POST_BY_URL = {p[3]: p for p in POSTS}
ALL_POSTS = sorted(POSTS, key=lambda p: p[0], reverse=True)


def P(slug):
    for p in POSTS:
        if p[3].endswith(slug):
            return p
    raise KeyError(slug)




def date_hi(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS_HI[int(m) - 1]} {y}"


def date_en(iso):
    y, m, d = iso.split("-")
    return f"{int(d)} {MONTHS_EN[int(m) - 1]} {y}"


# (path, key, nav hi, nav en)
pages = [
    ("", "home", "होम", "Home"),
    ("start/", "start", "शुरू करें", "Start here"),
    ("basics/", "basics", "बेसिक्स", "Basics"),
    ("pdf/", "pdf", "PDF पढ़ें", "Read PDFs"),
    ("checklist/", "checklist", "जाँच सूची", "Checklist"),
    ("scam-steps/", "scamsteps", "ठगी के 6 कदम", "Scam: 6 steps"),
    ("about/", "about", "परिचय", "About"),
    ("topics/", "topics", "विषय", "Topics"),
    ("articles/", "articles", "सभी लेख", "All articles"),
    ("accessibility/", "access", "एक्सेसिबिलिटी", "Accessibility"),
    ("join/", "join", "जुड़ें", "Join"),
    ("concern/", "concern", "शिकायत", "Concern"),
    ("news/", "news", "समाचार", "News"),
    ("reports/", "reports", "रिपोर्ट", "Reports"),
    ("rights/", "rights", "अधिकार", "Rights"),
    ("study/", "study", "पढ़ाई", "Study"),
    ("contact/", "contact", "संपर्क", "Contact"),
    ("feedback/", "feedback", "सुझाव", "Feedback"),
    ("privacy/", "privacy", "गोपनीयता", "Privacy"),
    ("terms/", "terms", "शर्तें", "Terms"),
]

meta = {
    "home": ("होम", "Home"),
    "about": ("हमारे बारे में", "About"),
    "topics": ("विषय", "Topics"),
    "articles": ("सभी लेख", "All articles"),
    "access": ("एक्सेसिबिलिटी और ऐड-ऑन", "Accessibility and add-ons"),
    "join": ("जुड़ें", "Join and contribute"),
    "concern": ("शिकायत दर्ज करें", "Raise a concern"),
    "news": ("समाचार", "News"),
    "reports": ("रिपोर्टें", "Reports"),
    "rights": ("अधिकार", "Rights"),
    "study": ("पढ़ाई", "Study"),
    "contact": ("संपर्क", "Contact"),
    "feedback": ("सुझाव", "Feedback"),
    "privacy": ("गोपनीयता सूचना", "Privacy notice"),
    "terms": ("नियम और शर्तें", "Terms and conditions"),
}


def bi(hi, en, tag="span"):
    return f'<{tag} lang="hi" data-l="hi">{hi}</{tag}> <{tag} lang="en" data-l="en">{en}</{tag}>'


def nav(cur, root):
    o = ""
    for p, k, h, e in pages:
        c = ' aria-current="page"' if k == cur else ''
        href = (root + p) or './'
        o += f'<li><a href="{href}"{c}>{bi(h, e)}</a></li>'
    bc = ' aria-current="page"' if cur == "blog" else ''
    o += f'<li><a href="{BLOG}" rel="noopener"{bc}>{bi("ब्लॉग", "Blog")}</a></li>'
    return o


DEFAULT_DESC = "साइबर सुरक्षा, ऑनलाइन ठगी, प्राइवेसी और एक्सेसिबिलिटी की सरल हिंदी और अंग्रेज़ी जानकारी। / Simple guides on cybersecurity, scams, privacy and accessibility."
DESCS = {
    "start": "कहाँ से शुरू करें: नए दृष्टिबाधित उपयोगकर्ता के लिए 3 कदम — TalkBack चालू करें, पहले 5 काम सीखें, साइट के 5 काम के पन्ने। / Where to start: 3 steps for new users.",
    "basics": "NVDA के 10 ज़रूरी कीस्ट्रोक और TalkBack के 10 gesture, हर एक के सामने उसका काम; NVDA डाउनलोड और TalkBack मदद के लिंक। / 10 NVDA keystrokes and 10 TalkBack gestures, each with its job.",
    "pdf": "PDF पढ़ने लायक कैसे बनाएँ: एक्सेसिबल कॉपी माँगें, Google Drive से Google Docs, OCR ऐड-ऑन और Windows Text Extractor, फ़ोन पर Google Lens। / How to make a PDF readable: four ways.",
    "scamsteps": "ठगी हो जाए तो 6 कदम: बैंक को कॉल और कार्ड या UPI बंद, 1930 पर कॉल, cybercrime.gov.in पर शिकायत, शिकायत नंबर सहेजें, बैंक को लिखित शिकायत। / 6 steps after a scam.",
    "checklist": "क्या यह असली है? पैसे भेजने, ऐप इंस्टॉल करने या KYC से पहले पूछने के 10 सवाल। / Is this real? 10 questions to ask before paying, installing an app or doing KYC.",
}


def page(cur, root, title_hi, title_en, body):
    return f'''<!DOCTYPE html>
<html lang="hi" data-lang="both">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; connect-src 'self' https://formsubmit.co; form-action 'self' https://formsubmit.co; base-uri 'self'">
<title>{title_hi} | {title_en} | {SITE}</title>
<meta name="description" content="{DESCS.get(cur, DEFAULT_DESC)}">
<link rel="stylesheet" href="{root}style.css"></head>
<body>
<a class="skip" href="#main"><span lang="hi" data-l="hi">मुख्य सामग्री पर जाएँ</span> <span lang="en" data-l="en">Skip to main content</span></a>
<header role="banner">
<p class="brand"><a href="{root if root else './'}">{SITE}</a></p>
<div class="tools" role="group" aria-labelledby="lang-h">
<span id="lang-h"><span lang="hi" data-l="hi">भाषा:</span> <span lang="en" data-l="en">Language:</span></span>
<button type="button" class="langbtn" data-set="both" aria-pressed="true">दोनों Both</button>
<button type="button" class="langbtn" data-set="hi" aria-pressed="false">हिन्दी</button>
<button type="button" class="langbtn" data-set="en" aria-pressed="false">English</button>
</div>
<div class="tools" role="group" aria-label="सहायता / Reading tools">
<button type="button" id="btn-listen" aria-pressed="false"><span lang="hi" data-l="hi">सुनें</span> <span lang="en" data-l="en">Listen</span></button>
<button type="button" id="btn-dark" aria-pressed="false"><span lang="hi" data-l="hi">डार्क मोड</span> <span lang="en" data-l="en">Dark mode</span></button>
<button type="button" id="btn-motion" aria-pressed="false"><span lang="hi" data-l="hi">एनिमेशन बंद</span> <span lang="en" data-l="en">Stop animation</span></button>
</div>
<div class="tools" role="group" aria-labelledby="tr-h">
<label id="tr-h" for="tr-lang"><span lang="hi" data-l="hi">इस पेज का अनुवाद करें:</span> <span lang="en" data-l="en">Translate this page:</span></label>
<select id="tr-lang"><option value="bn">Bengali</option><option value="gu">Gujarati</option><option value="kn">Kannada</option><option value="ml">Malayalam</option><option value="mr">Marathi</option><option value="pa">Punjabi</option><option value="ta">Tamil</option><option value="te">Telugu</option><option value="ur">Urdu</option><option value="ar">Arabic</option><option value="es">Spanish</option><option value="fr">French</option><option value="de">German</option><option value="ja">Japanese</option><option value="zh-CN">Chinese (Simplified)</option></select>
<button type="button" id="btn-tr"><span lang="hi" data-l="hi">अनुवाद करें</span> <span lang="en" data-l="en">Translate</span></button>
</div>
<nav aria-label="मुख्य / Main"><ul>{nav(cur, root)}</ul></nav>
</header>
<p id="status" class="sr" role="status" aria-live="polite"></p>
<main id="main" tabindex="-1">
{body}
</main>
<footer role="contentinfo"><p>{bi("यह एक शैक्षिक प्रोजेक्ट है। यहाँ की जानकारी सामान्य मार्गदर्शन है, कानूनी या बैंकिंग सलाह नहीं।", "This is an educational project. The information is general guidance, not legal or banking advice.")}</p>
<p>{bi("संपर्क और दुरुपयोग की सूचना:", "Contact and report misuse:")} <a href="mailto:{MAIL}">{MAIL}</a></p>
<p><a href="{root}privacy/">{bi("गोपनीयता सूचना", "Privacy notice")}</a> <a href="{root}terms/">{bi("नियम और शर्तें", "Terms and conditions")}</a></p>
<p>{bi("अनुवाद बटन Google Translate खोलता है।", "The Translate button opens Google Translate, which is run by Google.")}</p>
<p>Mission: to make cyber safe for everyone — spreading awareness in simple Hindi, especially for visually impaired and screen-reader users. Mysterious World of Internet is a student-run organisation, not a registered entity.</p>
<p>{bi("अंतिम अपडेट: " + date_hi(LAST_MOD_ISO), "Last updated: " + date_en(LAST_MOD_ISO))}</p>
<p>&copy; 2026 Mysterious World of Internet</p></footer>
<script src="{root}app.js"></script></body></html>'''


def h1(hi, en):
    return f'<h1 id="top" tabindex="-1">{bi(hi, en)}</h1>'


def ext(url, hi, en):
    return f'<a href="{url}" rel="noopener">{bi(hi, en)}</a>'


def card(hi, en, dhi, den, url=None):
    if url:
        link = f'<p><a href="{url}" rel="noopener">{bi("पूरा लेख पढ़ें", "Read the article")}</a></p>'
    else:
        link = f'<p>{bi("जल्द आ रहा है", "Coming soon")}</p>'
    return f'<li><h3>{bi(hi, en)}</h3><p>{bi(dhi, den)}</p>{link}</li>'


# ---------------------------------------------------------------- home
home_inner = h1("Mysterious World of Internet में आपका स्वागत है", "Welcome to Mysterious World of Internet") + f'''
<p id="name-greet" class="ok" hidden><span lang="hi" data-l="hi">नमस्ते, <span class="nm"></span>! आपका स्वागत है।</span> <span lang="en" data-l="en">Hello, <span class="nm"></span>! Welcome.</span></p>
<p class="banner"><a href="start/">{bi("नए हैं? यहाँ से शुरू करें: 3 आसान कदम", "New here? Start here: 3 easy steps")}</a></p>
<p>{bi("यहाँ दृष्टिबाधित और कम दिखने वाले लोगों के लिए आसान हिन्दी और अंग्रेज़ी में जानकारी मिलती है, फ़ोन और कंप्यूटर, स्क्रीन रीडर, पढ़ाई की सामग्री, रोज़मर्रा के काम, assistive ऐप्स और ऐड-ऑन, और साइबर सुरक्षा। साइट स्क्रीन रीडर के साथ चलाने के लिए बनाई गई है।", "Plain Hindi and English guides for blind and low-vision users: phones and computers, screen readers, study material, everyday tasks, assistive apps and add-ons, and staying safe online. This site is built to work well with screen readers.")}</p>
<section aria-labelledby="h-find"><h2 id="h-find">{bi("आप क्या पाएँगे", "What you will find")}</h2><ul>
<li>{bi("तकनीक सीखें: फ़ोन, कंप्यूटर, NVDA, TalkBack, कीबोर्ड।", "Learn technology: phone, computer, NVDA, TalkBack, keyboard.")}</li>
<li>{bi("पढ़ाई की सामग्री: स्क्रीन रीडर से पढ़ने लायक किताबें, नोट्स, वीडियो।", "Study material: books, notes and videos that work with screen readers.")}</li>
<li>{bi("रोज़मर्रा के काम: बैंक, रेल टिकट, UDID, परीक्षा फ़ॉर्म, अस्पताल।", "Everyday tasks: banking, train tickets, UDID, exam forms, hospital.")}</li>
<li>{bi("assistive ऐप्स और ऐड-ऑन: जो हमने खुद आज़माए।", "Assistive apps and add-ons: ones we have tried ourselves.")}</li>
<li>{bi("साइबर सुरक्षा: ठगी, OTP, QR, फ़िशिंग से बचाव।", "Cyber safety: staying safe from scams, OTP, QR and phishing.")}</li></ul></section>
<section aria-labelledby="h-join"><h2 id="h-join">{bi("हमसे जुड़ें", "Join us")}</h2>
<p>{bi("स्वयंसेवक, सहायक, टेस्टिंग उपयोगकर्ता या सहयोगी संस्था के रूप में जुड़ सकते हैं। साथ मिलकर हम साइबर सुरक्षा की जानकारी ज़्यादा लोगों तक पहुँचा सकते हैं।", "You can join as a Volunteer, Helper, Testing user or Collaborating organisation. Together we can take cyber safety information to more people.")}</p>
<p><a href="join/">{bi("जुड़ने के लिए योगदान पन्ना देखें", "See the Join page")}</a></p>
<p>{bi("यह एक व्यक्तिगत पहल है और अभी पंजीकृत नहीं है। हम यहाँ कोई पैसा नहीं लेते।", "This is a personal initiative and is not registered yet. We take no money on this site.")}</p></section>
<section aria-labelledby="h-latest"><h2 id="h-latest">{bi("ब्लॉग से नया", "Latest from the blog")}</h2>
<article><h3>{bi("Credit Card Limit Increase Scam क्या है? कॉल पर CVV और OTP मांगकर Fraud करने का पूरा सच", "Credit card limit increase scam: calls that ask for your CVV and OTP")}</h3>
<p>{bi("बैंक के नाम पर कॉल आती है और लिमिट बढ़ाने के बहाने कार्ड नंबर, CVV और OTP मांगा जाता है। असली लिमिट बढ़ोतरी बैंक के App में खुद होती है, फोन पर कुछ भी नहीं बताना है।", "A call in the bank's name asks for your card number, CVV and OTP in the name of a limit increase. A real limit increase happens inside your bank app, so nothing should be shared on a call.")}</p>
<p>{ext(P("credit-card-limit-increase-scam.html")[3], "Credit Card सुरक्षा गाइड पढ़ें", "Read the credit card safety guide")}</p></article>
<article><h3>{bi("Digital Gold Scams का सच: फर्जी Gold Trading Apps और Guaranteed Return के जाल", "Digital Gold Scams: fake gold trading apps and guaranteed returns")}</h3>
<p>{bi("Telegram, WhatsApp और कुछ Apps पर हर महीने सोने पर पक्का मुनाफे के झांसे। गाइड में बताया है कि Guaranteed Return का वादा क्यों खतरनाक है, नकली Gold App कैसे काम करते हैं, और असली-नकली में फर्क कैसे पहचानें।", "Fake gold trading apps and guaranteed return offers on Telegram, WhatsApp and some apps. This guide explains why a guaranteed return is a red flag, how fake gold apps work, and how to tell a real company from a fake one.")}</p>
<p>{ext(P("digital-gold-scam.html")[3], "Digital Gold गाइड पढ़ें", "Read the Digital Gold guide")}</p></article>
<article><h3>{bi("सफर में पब्लिक Wi-Fi: ईविल ट्विन नेटवर्क, नकली लॉगिन पेज और मॉडेड फाइल-शेयर APK", "Public Wi-Fi on the go: Evil Twin networks, fake login pages and modded file-share APKs")}</h3>
<p>{bi("पब्लिक Wi-Fi नकली हो सकता है: मिलता-जुलता ईविल ट्विन नेटवर्क या नकली कैप्टिव पोर्टल पेज सफर के दौरान बैंक डिटेल और लॉगिन सेशन ले सकता है। गाइड में तरीके और पाँच आदतें बताई गई हैं।", "Public Wi-Fi can be faked: a lookalike Evil Twin network or a fake captive-portal login page can capture bank details and login sessions while you travel. This guide explains those tricks, including modded file-share APKs, and five habits that keep your data safe.")}</p>
<p>{ext(P("public-wifi-evil-twin-fake-file-share-apk.html")[3], "Wi-Fi सुरक्षा गाइड पढ़ें", "Read the Wi-Fi safety guide")}</p></article>
<p><a href="articles/">{bi("सभी लेख देखें", "See all articles")}</a></p>
</section>
<section aria-labelledby="h-links"><h2 id="h-links">{bi("हमें यहाँ फ़ॉलो करें", "Follow us here")}</h2><ul>
<li>{ext(BLOG, "ब्लॉग", "Blog")}</li>
<li>{ext(YT, "YouTube चैनल", "YouTube channel")}</li>
<li>{ext(IG, "इंस्टाग्राम प्रोफ़ाइल", "Instagram profile")}</li>
<li>{ext(LN, "लिंक्डइन पेज", "LinkedIn page")}</li>
</ul></section>
<section aria-labelledby="h-tip"><h2 id="h-tip">{bi("आज की सुरक्षा टिप", "Safety tip")}</h2>
<p>{bi("कोई भी बैंक, पुलिस या कंपनी फ़ोन पर आपसे OTP, PIN या पासवर्ड नहीं माँगती। माँगे तो कॉल काट दें।", "No bank, police officer or company will ask for your OTP, PIN or password on a call. If someone does, hang up.")}</p></section><section aria-labelledby="h-quick"><h2 id="h-quick">{bi("जल्दी काम की चीज़ें", "Quick links")}</h2><ul><li><a href="checklist/">{bi("क्या यह असली है? 10 सवाल", "Is this real? 10 questions")}</a> — {bi("पैसे भेजने या ऐप इंस्टॉल करने से पहले।", "Before sending money or installing an app.")}</li><li><a href="scam-steps/">{bi("ठगी हो जाए तो 6 कदम", "6 steps if you are scammed")}</a> — {bi("बैंक, 1930 और cybercrime.gov.in।", "Bank, 1930 and cybercrime.gov.in.")}</li><li><a href="pdf/">{bi("PDF पढ़ने लायक कैसे बनाएँ", "How to make a PDF readable")}</a> — {bi("चार आसान तरीके।", "Four simple ways.")}</li><li><a href="basics/">{bi("NVDA और TalkBack की शुरुआत", "NVDA and TalkBack basics")}</a> — {bi("10 कीस्ट्रोक और 10 gesture।", "10 keystrokes and 10 gestures.")}</li></ul></section>'''

GATE = f'''<section class="gate" id="name-gate" aria-labelledby="gate-title">
<h1 id="gate-title">{bi("आपका स्वागत है", "Welcome")}</h1>
<p>{bi("आगे बढ़ने से पहले अपना नाम लिखें। नाम सिर्फ़ इसी ब्राउज़र में सेव रहेगा, हमारे पास नहीं भेजा जाता।", "Please write your name before you go ahead. The name is saved only in this browser and is not sent to us.")}</p>
<form id="name-form" novalidate>
<p><label for="name-input">{bi("आपका नाम", "Your name")}</label>
<input id="name-input" name="name" type="text" autocomplete="name" maxlength="40" aria-describedby="name-hint"></p>
<p id="name-hint" class="hint">{bi("नाम खाली है तो आगे बढ़ें बटन काम नहीं करेगा।", "If the name is empty, the Continue button will not work.")}</p>
<p><button type="submit" id="name-next" disabled>{bi("आगे बढ़ें", "Continue")}</button></p>
<p id="name-err" class="formmsg err" role="alert"></p>
</form>
<p><a href="#main" id="name-skip">{bi("बिना नाम के आगे बढ़ें (सिर्फ़ इस बार)", "Continue without a name (this visit only)")}</a></p>
<noscript><p class="err">{bi("नाम वाला द्वार चलाने के लिए JavaScript चालू रखें। या सीधे ये पन्ने खोलें:", "Keep JavaScript on for the name gate to work. Or open these pages directly:")} <a href="start/">{bi("कहाँ से शुरू करें", "Where to start")}</a>, <a href="topics/">{bi("विषय", "Topics")}</a></p></noscript>
</section>'''

home = GATE + '<div id="home-content" hidden>' + home_inner + '</div>'

# ---------------------------------------------------------------- about
about = h1("हमारे बारे में", "About") + f'''
<p>{bi("Mysterious World of Internet दृष्टिबाधित और कम दिखने वाले लोगों के लिए आसान हिन्दी और अंग्रेज़ी में जानकारी देने वाला प्रोजेक्ट है: फ़ोन और कंप्यूटर, स्क्रीन रीडर, पढ़ाई की सामग्री, रोज़मर्रा के काम, assistive ऐप्स और ऐड-ऑन, और साइबर सुरक्षा। साइट स्क्रीन रीडर के साथ अच्छी तरह चलने के लिए बनाई गई है।", "Mysterious World of Internet is a project that shares plain Hindi and English information for blind and low-vision users: phones and computers, screen readers, study material, everyday tasks, assistive apps and add-ons, and staying safe online. The site is built to work well with screen readers.")}</p>
<h2>{bi("हम क्यों लिखते हैं", "Why we write")}</h2>
<p>{bi("ऑनलाइन ठगी से बचने की जानकारी हर किसी तक सरल भाषा में पहुँचे, खासकर दृष्टिबाधित और स्क्रीन रीडर इस्तेमाल करने वाले लोगों तक।", "So that everyone can get scam safety information in plain language, especially blind and low-vision people and screen reader users.")}</p>
<section aria-labelledby="h-are"><h2 id="h-are">{bi("हम क्या हैं, हम क्या नहीं हैं", "What we are and what we are not")}</h2>
<h3>{bi("हम क्या हैं", "What we are")}</h3><ul>
<li>{bi("Mysterious World of Internet एक व्यक्तिगत पहल है, जिसे Shyam Choudhary चलाते हैं।", "Mysterious World of Internet is a personal initiative run by Shyam Choudhary.")}</li>
<li>{bi("हम साइबर सुरक्षा और एक्सेसिबिलिटी की आसान जानकारी हिंदी और अंग्रेज़ी में साझा करते हैं।", "We share simple cyber safety and accessibility information in Hindi and English.")}</li>
<li>{bi("हमारा काम ब्लॉग, YouTube चैनल, यह वेबसाइट और सोशल मीडिया पेज पर होता है।", "Our work is on a blog, a YouTube channel, this website and social media pages.")}</li>
<li>{bi("साइट सिर्फ़ दिव्यांग समुदाय के लिए नहीं है। हर वह व्यक्ति जुड़ सकता है जो सुरक्षित इंटरनेट और एक्सेसिबिलिटी के लिए कुछ करना चाहता है।", "This site is not only for the disabled community. Anyone who wants to do something for a safer internet and accessibility can join.")}</li></ul>
<h3>{bi("हम क्या नहीं हैं", "What we are not")}</h3><ul>
<li>{bi("हम पंजीकृत संस्था (NGO, ट्रस्ट या कंपनी) नहीं हैं। अभी पंजीकरण नहीं हुआ है।", "We are not a registered organisation (NGO, trust or company). Registration has not been done yet.")}</li>
<li>{bi("हम सरकारी विभाग, पुलिस, बैंक, वकील या डॉक्टर नहीं हैं। हम पैसे वापस नहीं दिला सकते और कानूनी या इलाज की सलाह नहीं देते।", "We are not a government office, the police, a bank, a lawyer or a doctor. We cannot recover money and we do not give legal or medical advice.")}</li>
<li>{bi("हम नौकरी, पैसा, मदद या किसी नतीजे का वादा नहीं करते।", "We do not promise a job, money, help or any result.")}</li>
<li>{bi("हम किसी बड़ी कंपनी या संस्था से जुड़े नहीं हैं और उनके नाम पर कुछ नहीं करते।", "We are not connected to any big company or organisation and we do not act in their name.")}</li></ul>
<h3>{bi("कोई झूठा दावा नहीं", "No false claims")}</h3><ul>
<li>{bi("हम कोई बनावटी संख्या, उपलब्धि, पुरस्कार या साझेदारी का दावा नहीं करते।", "We do not claim any made-up number, achievement, award or partnership.")}</li>
<li>{bi("जो आँकड़ा या खबर यहाँ दिखेगी, उसका स्रोत और तारीख साथ लिखी होगी।", "Any number or news shown here will come with its source and date.")}</li>
<li>{bi("इस साइट पर कोई बैंक या UPI जानकारी नहीं है और हम यहाँ कभी पैसे नहीं लेते। अगर कोई हमारे नाम पर पैसे माँगे, तो उसे कुछ न दें और हमें ईमेल करें।", "This site shows no bank or UPI details and we never take money here. If anyone asks you for money in our name, do not give anything and email us.")}</li>
<li>{bi("अगर कोई हमारे नाम पर कॉल करके OTP, पासवर्ड या पैसे माँगे, तो वह हम नहीं हैं।", "If someone calls in our name asking for an OTP, password or money, it is not us.")}</li></ul></section>
<section aria-labelledby="h-can"><h2 id="h-can">{bi("हम क्या कर सकते हैं", "What we can do")}</h2><ul>
<li>{bi("साइबर सुरक्षा और ऑनलाइन ठगी से बचाव की जानकारी साझा करना।", "Share information on cyber safety and staying safe from online scams.")}</li>
<li>{bi("दृष्टिबाधित और कम दिखने वाले उपयोगकर्ताओं के लिए एक्सेसिबल तरीके बताना।", "Share accessible ways for blind and low-vision users.")}</li>
<li>{bi("साइट और ऐप की एक्सेसिबिलिटी की कमियाँ सम्मान से उठाना और सुधार की कोशिश करना।", "Raise accessibility gaps politely and try to get them fixed.")}</li>
<li>{bi("लोगों को एक-दूसरे की मदद के लिए जोड़ना, जैसे किसी की पढ़ाई में मदद।", "Connect people so they can help each other, for example with studies.")}</li></ul></section>
<section aria-labelledby="h-msg"><h2 id="h-msg">{bi("संदेशों के बारे में सच", "The truth about messages")}</h2>
<p>{bi("हर संदेश पढ़ पाना संभव नहीं है। फिर भी हम उन्हें पढ़ने की कोशिश करते हैं। बहुत ज़रूरी बात के लिए ईमेल करें।", "It is not possible to read every message. We still try to read them. For something very urgent, email us.")}</p>
<p>{bi("ईमेल:", "Email:")} <a href="mailto:{MAIL}">{MAIL}</a></p></section>
<section aria-labelledby="h-mis"><h2 id="h-mis">{bi("दुरुपयोग की सूचना", "Report misuse")}</h2>
<p>{bi("इस साइट का इस्तेमाल किसी भी गैरकानूनी या हानिकारक काम के लिए नहीं किया जा सकता। दुरुपयोग की सूचना ईमेल पर दें।", "This site must not be used for anything illegal or harmful. Report misuse by email.")}</p>
<p><a href="mailto:{MAIL}">{MAIL}</a></p></section>'''

# ---------------------------------------------------------------- topics
more_posts = ["public-wifi-evil-twin-fake-file-share-apk.html", "ghost-tap-fake-kyc-apk.html", "malware-kya-hai-types-aur-bachne-ke-tarike.html"]
extra_items = ""
for slug in more_posts:
    iso, thi, ten, url = P(slug)
    extra_items += f'<li><h3><a href="{url}" rel="noopener">{bi(thi, ten)}</a></h3><p>{bi("तारीख: " + date_hi(iso), "Date: " + date_en(iso))}</p></li>\n'

topics = h1("विषय", "Topics") + f'''
<p>{bi("ब्लॉग पर ये विषय पहले से हैं। हर विषय के लेख ब्लॉग पर पढ़ें।", "These topics are covered on the blog. Read each full article on the blog.")}</p>
<section aria-labelledby="t1"><h2 id="t1">{bi("बैंकिंग और वित्तीय ठगी", "Banking and financial scams")}</h2><ul>
{card("कार्ड लिमिट बढ़ाने का स्कैम", "Credit card limit increase scam", "बैंक लिमिट बढ़ाने के लिए फ़ोन पर CVV या OTP नहीं मांगता; असली बदलाव बैंक के App में होता है।", "A bank never asks for CVV or OTP on a call to raise your limit; a real change happens in the bank app.", P("credit-card-limit-increase-scam.html")[3])}
{card("OTP स्कैम", "OTP scams", "OTP कभी किसी से साझा न करें।", "Never share an OTP.", P("otp-scam-20.html")[3])}
{card("QR कोड स्कैम", "QR code scams", "पैसे पाने के लिए QR स्कैन करने की ज़रूरत नहीं होती।", "You never need to scan a QR code to receive money.", P("qr-code-scam-upi-fraud-se-kaise-bachen.html")[3])}
{card("Digital Gold और निवेश ठगी", "Digital gold and investment scams", "पक्के मुनाफे का वादा करने वाले App और Group से बचें।", "Stay away from apps and groups that promise guaranteed returns.", P("digital-gold-scam.html")[3])}</ul></section>
<section aria-labelledby="t2"><h2 id="t2">{bi("फ़िशिंग और सोशल मीडिया", "Phishing and social media")}</h2><ul>
{card("फ़िशिंग", "Phishing", "नकली लिंक और संदेशों को पहचानना।", "How to spot fake links and messages.", P("phishing-online-fraud.html")[3])}
{card("नकली AI ऐप्स", "Fake AI apps", "अनजान ऐप इंस्टॉल करने से पहले जाँचें।", "Check before you install unknown apps.", P("fake-ai-apps-websites-se-kaise-bachen.html")[3])}
{card("e-Challan ठगी", "e-Challan scams", "नकली चालान संदेश और लिंक से सावधान रहें।", "Be careful with fake challan messages and links.", P("e-challan-scam-fake-traffic-challan-se-bachen.html")[3])}</ul></section>
<section aria-labelledby="t3"><h2 id="t3">{bi("AI और प्राइवेसी", "AI and privacy")}</h2><ul>
{card("वॉइस क्लोनिंग", "Voice cloning", "किसी की आवाज़ में नकली कॉल से कैसे बचें।", "How to avoid fake calls in a known voice.", P("ai-voice-cloning-scam-fake-voice-calls.html")[3])}
{card("डिजिटल फुटप्रिंट", "Digital footprint", "ऑनलाइन आपकी कौन सी जानकारी दिखती है।", "What information about you is visible online.", P("social-media-digital-footprint-privacy.html")[3])}
{card("स्मार्ट होम सुरक्षा", "Smart home security", "IoT डिवाइस सुरक्षित रखना।", "Keeping IoT devices safe.", P("smart-home-iot-security-wi-fi-router.html")[3])}
{card("फोटो की EXIF जानकारी", "EXIF data in photos", "फोटो में छुपी लोकेशन और निजी जानकारी।", "Hidden location and personal information in photos.", P("exif-data-photo-location-privacy.html")[3])}</ul></section>
<section aria-labelledby="t4"><h2 id="t4">{bi("और लेख", "More articles")}</h2>
<p>{bi("ये लेख ऊपर के किसी विषय में नहीं आते, इसलिए इन्हें यहाँ अलग रखा है।", "These articles do not fit the topics above, so they are listed here.")}</p><ul>
{extra_items}</ul></section>
<p><a href="../articles/">{bi("सभी लेख एक जगह देखें", "See all articles in one place")}</a></p>
<p>{ext(BLOG, "ब्लॉग पर सभी लेख पढ़ें", "Read all articles on the blog")}</p>'''

# ---------------------------------------------------------------- accessibility
access = h1("एक्सेसिबिलिटी और NVDA ऐड-ऑन", "Accessibility and NVDA add-ons") + f'''
<p>{bi("यह हिस्सा दृष्टिबाधित उपयोगकर्ताओं के लिए है।", "This section is for blind and low vision users.")}</p>
<section aria-labelledby="a-use"><h2 id="a-use">{bi("इस साइट का इस्तेमाल कैसे करें", "How to use this site")}</h2><ul>
<li>{bi("भाषा: ऊपर \"भाषा\" में तीन बटन हैं: \"दोनों Both\", \"हिन्दी\" और \"English\"। जिस बटन पर Enter या Space दबाएँगे, पूरा पेज उसी भाषा में दिखेगा और आपकी पसंद इसी ब्राउज़र में सेव रहेगी।", "Language: at the top, under Language, there are three buttons: Both, Hindi and English. Press Enter or Space on one and the whole page shows in that choice; it stays saved in this browser.")}</li>
<li>{bi("सुनें (Listen): ऊपर \"सुनें Listen\" बटन दबाने पर पेज की मुख्य सामग्री ब्राउज़र की आवाज़ में पढ़ी जाती है। दोबारा दबाने पर पढ़ना रुक जाता है। आवाज़ फ़ोन या कंप्यूटर की सेटिंग पर निर्भर है; अगर आवाज़ न चले तो फ़ोन पर TalkBack या कंप्यूटर पर NVDA से पढ़ें।", "Listen: pressing the Listen button at the top reads the main content aloud in the browser's voice. Press it again to stop. The voice depends on your phone or computer settings; if no voice plays, read with TalkBack on the phone or NVDA on the computer.")}</li>
<li>{bi("डार्क मोड: \"डार्क मोड Dark mode\" बटन से रंग उलट जाते हैं और रोशनी कम पड़ती है। दोबारा दबाने पर सामान्य रंग लौट आते हैं।", "Dark mode: the Dark mode button switches to a dark colour scheme with less glare. Press again to return to the normal colours.")}</li>
<li>{bi("एनिमेशन बंद: \"एनिमेशन बंद Stop animation\" बटन से हिलने-डुलने वाली चीज़ें रुक जाती हैं।", "Stop animation: the Stop animation button stops moving elements.")}</li>
<li>{bi("अनुवाद: \"इस पेज का अनुवाद करें\" सूची में से कोई भाषा चुनकर \"अनुवाद करें\" दबाएँ; पेज Google Translate में खुलेगा।", "Translate: choose a language from the Translate this page list and press Translate; the page opens in Google Translate.")}</li>
<li>{bi("स्किप लिंक: कीबोर्ड से पहला Tab दबाने पर \"मुख्य सामग्री पर जाएँ\" लिंक मिलता है, जो सीधे पेज की सामग्री पर ले जाता है।", "Skip link: the first Tab on a keyboard reaches the Skip to main content link, which jumps straight to the page content.")}</li></ul>
<p>{bi("साइट की हर सेटिंग (भाषा, डार्क मोड, एनिमेशन) आपके ही ब्राउज़र में रहती है, हमारे पास नहीं जाती।", "Every setting (language, dark mode, animation) stays in your own browser and is not sent to us.")}</p></section>
<section aria-labelledby="a1"><h2 id="a1">{bi("NVDA ऐड-ऑन", "NVDA add-ons")}</h2>
<h3>{bi("Vocabulary Saver", "Vocabulary Saver")}</h3>
<p>{bi("Vocabulary Saver हमारा NVDA ऐड-ऑन है: जापानी शब्दावली सीखने के लिए शब्द, अर्थ और व्याकरण नोट्स पाठ के हिसाब से सेव करें और छोटे quiz से अभ्यास करें। यह NVDA Add-on Store पर live है (version 0.1.1, GPL v2, प्रकाशक Shyam Choudhary)।", "Vocabulary Saver is our NVDA add-on: save Japanese words, meanings and grammar notes lesson by lesson and practise with short quizzes. It is live on the NVDA Add-on Store (version 0.1.1, GPL v2, publisher Shyam Choudhary).")}</p>
<ul>
<li>{ext("https://addonstore.nvaccess.org/?addonId=vocabularySaver&amp;apiVersion=2026.1.1&amp;channel=stable&amp;language=en", "NVDA Add-on Store पर Vocabulary Saver", "Vocabulary Saver on the NVDA Add-on Store")}</li>
<li>{ext("https://github.com/choudharyshyam5-ctrl/vocabulary-saver", "GitHub पर कोड और Issues", "Code and Issues on GitHub")} — GPL v2, मुफ़्त / free</li>
<li>{bi("Telegram चैनल: सवाल और सुझाव के लिए", "Telegram channel: for questions and suggestions")}</li>
<li>{ext("https://www.nvaccess.org/download/", "NVDA स्क्रीन रीडर (आधिकारिक साइट)", "NVDA screen reader (official site)")}</li>
</ul>
<p><a href="../basics/">{bi("NVDA के 10 कीस्ट्रोक और TalkBack के 10 gesture एक जगह", "10 NVDA keystrokes and 10 TalkBack gestures in one place")}</a></p>
</section>
<section aria-labelledby="a2"><h2 id="a2">{bi("इस साइट की एक्सेसिबिलिटी", "Accessibility of this site")}</h2><ul>
<li>{bi("मुख्य सामग्री पर जाने का स्किप लिंक।", "Skip link to main content.")}</li>
<li>{bi("सही हेडिंग, लैंडमार्क और सूचियाँ।", "Proper headings, landmarks and lists.")}</li>
<li>{bi("हिन्दी और अंग्रेज़ी का बटन, और साथ में दोनों भाषाएँ दिखाने की सुविधा।", "Language buttons for Hindi, English or both together.")}</li>
<li>{bi("सुनें बटन: ब्राउज़र की आवाज़ से पेज पढ़ता है।", "Listen button: reads the page with the browser voice.")}</li>
<li>{bi("डार्क मोड और एनिमेशन बंद करने का विकल्प।", "Dark mode and a stop-animation option.")}</li>
<li>{bi("फ़ॉर्म के हर खाने पर लेबल।", "Every form field has a label.")}</li></ul>
<p>{bi("कोई समस्या मिले तो सुझाव पेज पर बताएँ।", "If you find a problem, tell us on the feedback page.")}</p></section>'''

# ---------------------------------------------------------------- forms (third-party form service)
def hidden_fields(subj):
    return (f'<input type="hidden" name="_subject" value="{subj}">\n'
            f'<input type="hidden" name="_template" value="table">\n'
            f'<input type="hidden" name="_captcha" value="false">')


def hp(fid):
    return (f'<p class="hp" aria-hidden="true"><label for="{fid}-hp">'
            f'{bi("इस खाने को खाली छोड़ें (स्पैम से बचाव)", "Leave this field empty (spam protection)")}</label>'
            f'<input id="{fid}-hp" name="_honey" type="text" tabindex="-1" autocomplete="off"></p>')


def f_input(fid, name, lhi, len_, typ="text", req=True, ac=""):
    r = ' required' if req else ''
    a = f' autocomplete="{ac}"' if ac else ''
    return (f'<p><label for="{fid}-{name}">{bi(lhi, len_)}</label>\n'
            f'<input id="{fid}-{name}" name="{name}" type="{typ}"{a}{r}></p>')


def f_textarea(fid, name, lhi, len_, rows=5):
    return (f'<p><label for="{fid}-{name}">{bi(lhi, len_)}</label>\n'
            f'<textarea id="{fid}-{name}" name="{name}" rows="{rows}" required></textarea></p>')


def f_select(fid, name, lhi, len_, options):
    o = ''.join(f'<option value="{v}">{t}</option>' for v, t in options)
    return (f'<p><label for="{fid}-{name}">{bi(lhi, len_)}</label>\n'
            f'<select id="{fid}-{name}" name="{name}" required>'
            f'<option value="">चुनें / Choose</option>{o}</select></p>')


def fs_note():
    return f'<p>{bi("यहाँ भरा संदेश एक तीसरी फ़ॉर्म सेवा (third-party form service) के ज़रिए सीधे हमारे ईमेल पर आता है। नाम और ईमेल ज़रूरी हैं; फ़ोन नंबर देना आपकी मर्ज़ी है। पासवर्ड, OTP, PIN, कार्ड नंबर या आधार नंबर न भेजें।", "Your message here is sent through a third-party form service, straight to our email. Name and email are required; phone number is optional. Do not share passwords, OTPs, PINs, card numbers or Aadhaar numbers.")} <a href="../privacy/">{bi("गोपनीयता सूचना पढ़ें।", "Read the privacy notice.")}</a></p>'


def fs_form(fid, subj, fields):
    consent = bi("मैं सहमत हूँ कि मेरी जानकारी एक तीसरी फ़ॉर्म सेवा के ज़रिए इस प्रोजेक्ट के ईमेल पर भेजी जाए, और मैंने गोपनीयता सूचना पढ़ ली है।",
                 "I agree that my details may be sent to this project's email through a third-party form service, and I have read the privacy notice.")
    details_ok = bi("मेरी जानकारी सही है।", "My details are correct.")
    return f'''<form id="{fid}" class="fsform" action="{FORM_ENDPOINT}" method="POST" novalidate>
{hidden_fields(subj)}
{hp(fid)}
{fields}
<p class="check"><input id="{fid}-agree" name="agree" type="checkbox" required> <label for="{fid}-agree">{consent}</label></p>
<p class="check"><input id="{fid}-correct" name="correct" type="checkbox" required> <label for="{fid}-correct">{details_ok}</label></p>
<p><button type="submit">{bi("भेजें", "Send")}</button></p>
<p id="{fid}-status" class="formmsg" role="status" aria-live="polite"></p>
</form>
<p>{bi("अगर फ़ॉर्म से भेजने में दिक्कत आए, तो सीधे ईमेल करें:", "If the form does not work, email us directly:")} <a href="mailto:{MAIL}">{MAIL}</a></p>'''


def form(kind, subj):
    fid = kind.lower() + "form"
    fields = (f_input(fid, "name", "आपका नाम (ज़रूरी)", "Your name (required)", ac="name") + '\n' +
              f_input(fid, "email", "ईमेल (ज़रूरी)", "Email (required)", typ="email", ac="email") + '\n' +
              f_input(fid, "phone", "फ़ोन नंबर (चाहें तो)", "Phone number (optional)", typ="tel", req=False, ac="tel") + '\n' +
              f_textarea(fid, "message", "आपका संदेश (ज़रूरी)", "Your message (required)"))
    return fs_note() + '\n' + fs_form(fid, "MWI site - " + subj, fields)


contact = h1("संपर्क", "Contact") + f'''
<p>{bi("हमसे संपर्क करने के लिए नीचे दिया फ़ॉर्म भरें, या सीधे ईमेल करें।", "To contact us, fill in the form below, or email us directly.")}</p>
<p>{bi("ईमेल:", "Email:")} <a href="mailto:{MAIL}">{MAIL}</a></p>
<section aria-labelledby="c-follow"><h2 id="c-follow">{bi("YouTube और WhatsApp", "YouTube and WhatsApp")}</h2><ul>
<li>{ext(YT, "YouTube चैनल", "YouTube channel")}</li>
<li><a href="https://wa.me/917011568543" rel="noopener">{bi("WhatsApp: +91 70115 68543", "WhatsApp: +91 70115 68543")}</a></li>
<li>{ext(BLOG, "ब्लॉग", "Blog")}</li></ul>
<p>{bi("WhatsApp नंबर पर संदेश भेज सकते हैं। OTP, पासवर्ड या पैसे कभी न भेजें; हम कभी नहीं माँगते।", "You can send a message on the WhatsApp number. Never send an OTP, password or money; we never ask for them.")}</p></section>
<h2>{bi("संपर्क फ़ॉर्म", "Contact form")}</h2>''' + form("CONTACT", "Contact") + f'''
<p>{bi("हम जल्द जवाब देने की कोशिश करेंगे। हम यह वादा नहीं कर सकते कि हर संदेश का जवाब मिलेगा।", "We will try to reply soon. We cannot promise a reply to every message.")}</p>
<section aria-labelledby="c-mis"><h2 id="c-mis">{bi("दुरुपयोग की सूचना", "Report misuse")}</h2>
<p>{bi("अगर कोई हमारे नाम पर ठगी करे, धमकी दे या इस साइट का गलत इस्तेमाल करे, तो ईमेल करके बताएं।", "If someone uses our name to cheat people, threatens them or misuses this site, tell us by email.")}</p>
<p><a href="mailto:{MAIL}">{MAIL}</a></p></section>'''

feedback = h1("सुझाव", "Feedback") + f'''
<p>{bi("लेख, साइट या एक्सेसिबिलिटी पर आपकी राय हमारे लिए ज़रूरी है। कोई गलती दिखे या कुछ समझ न आए, तो बताएँ।", "Your thoughts on the articles, the site or its accessibility help us improve. If you spot a mistake or something is hard to use, tell us.")}</p>
<p>{bi("ईमेल:", "Email:")} <a href="mailto:{MAIL}">{MAIL}</a></p>
<h2>{bi("सुझाव फ़ॉर्म", "Feedback form")}</h2>''' + form("FEEDBACK", "Feedback")

# ---------------------------------------------------------------- join
join = h1("जुड़ें और योगदान दें", "Join and contribute") + f'''
<p>{bi("आप चार तरह से जुड़ सकते हैं। नीचे हर भूमिका का छोटा विवरण है और उसके बाद फ़ॉर्म।", "You can join in four ways. Each role has a short description below, followed by the form.")}</p>
<section aria-labelledby="j-roles"><h2 id="j-roles">{bi("भूमिका चुनें", "Choose a role")}</h2><ul>
<li><h3>{bi("स्वयंसेवक", "Volunteer")}</h3><p>{bi("ब्लॉग लेख लिखने, जाँचने, वीडियो बनाने या साइट में मदद करने के लिए। अपना समय अपनी मर्ज़ी से देते हैं। कोई वेतन या नौकरी का वादा नहीं।", "Help write or check blog articles, make videos, or help with the site. You give your time of your own free will. No salary or job promise.")}</p></li>
<li><h3>{bi("सहायक", "Helper")}</h3><p>{bi("दूसरों को, खासकर दृष्टिबाधित और कम दिखने वाले लोगों को, जानकारी, मार्गदर्शन या सही लोगों से संपर्क देना। मदद मुफ्त होगी, पैसे या एहसान नहीं माँगेंगे, लोगों की बातें गोपनीय रखेंगे।", "Offer information, guidance or connections to others, especially blind and low-vision people. The help is free, nobody may ask for money or favours, and what people share stays private.")}</p></li>
<li><h3>{bi("टेस्टिंग उपयोगकर्ता", "Testing user")}</h3><p>{bi("साइट, गाइड, टूल या ऐप को आज़माकर ईमानदार सुझाव देने के लिए। जैसे एंड्रॉइड फ़ोन पर टॉकबैक या कंप्यूटर पर NVDA से जाँचना।", "Try the site, guides, tools or apps and give honest feedback, for example checking with TalkBack on an Android phone or NVDA on a computer.")}</p></li>
<li><h3>{bi("सहयोगी संस्था", "Collaborating organisation")}</h3><p>{bi("कोई संस्था, स्कूल, कॉलेज, NGO या कंपनी जो साइबर सुरक्षा और एक्सेसिबिलिटी के काम में साथ आना चाहती है।", "An organisation, school, college, NGO or company that wants to work with us on cyber safety and accessibility.")}</p></li></ul></section>
<section aria-labelledby="j-mean"><h2 id="j-mean">{bi("जुड़ने का मतलब", "What joining means")}</h2><ul>
<li>{bi("जुड़ना भाग लेने का अनुरोध है। हम किसी भी अनुरोध को स्वीकार, टाल या मना कर सकते हैं, और किसी सदस्य को कभी भी हटा सकते हैं।", "Joining is a request to take part. We may accept, delay or decline any request, and may remove any member at any time.")}</li>
<li>{bi("उम्र 18 वर्ष या उससे ज़्यादा होनी चाहिए। 18 से कम हैं तो माता-पिता या अभिभावक की सहमति ज़रूरी है और वे फ़ॉर्म भरने में साथ दें।", "You must be 18 or older. If you are under 18, a parent or guardian must agree and help you fill in the form.")}</li>
<li>{bi("कोई नतीजे का वादा नहीं। ज़रूरत के अनुसार हम आपसे ईमेल पर संपर्क करेंगे।", "No promise of any result. We will contact you by email as needed.")}</li>
<li>{bi("हम आपसे कभी पैसे, OTP, पासवर्ड या बैंक की जानकारी नहीं माँगेंगे। कोई आपसे हमारे नाम पर पैसे माँगे तो हमें ईमेल करें।", "We will never ask you for money, an OTP, a password or bank details. If anyone asks you for money in our name, email us.")}</li>
<li><a href="../terms/">{bi("नियम और शर्तें पन्ने पर पढ़ें (जुड़ने से पहले)", "Read the terms and conditions page (before you join)")}</a></li></ul></section>
<section aria-labelledby="j-form"><h2 id="j-form">{bi("जुड़ने का फ़ॉर्म", "Join form")}</h2>
''' + fs_note() + f'''
''' + fs_form("joinform", "MWI site - Join",
    f_input("j", "name", "आपका नाम (ज़रूरी)", "Your name (required)", ac="name") + '\n' +
    f_input("j", "email", "ईमेल (ज़रूरी)", "Email (required)", typ="email", ac="email") + '\n' +
    f_input("j", "phone", "मोबाइल नंबर (चाहें तो)", "Phone number (optional)", typ="tel", req=False, ac="tel") + '\n' +
    f'<p><label for="j-role">{bi("आप किस भूमिका में जुड़ना चाहते हैं (ज़रूरी)", "Which role do you want (required)")}</label>\n'
    '<select id="j-role" name="role" required>'
    '<option value="">चुनें / Choose</option>'
    '<option value="Volunteer">स्वयंसेवक / Volunteer</option>'
    '<option value="Helper">सहायक / Helper</option>'
    '<option value="Testing user">टेस्टिंग उपयोगकर्ता / Testing user</option>'
    '<option value="Collaborating organisation">सहयोगी संस्था / Collaborating organisation</option>'
    '</select></p>\n' +
    f_input("j", "doing", "आप अभी क्या करते हैं (चाहें तो)", "What do you do now (optional)", req=False) + '\n' +
    f_textarea("j", "message", "आप क्यों जुड़ना चाहते हैं (ज़रूरी)", "Why do you want to join (required)", rows=4)) + f'''
<p><a href="../privacy/">{bi("अपनी जानकारी के बारे में गोपनीयता सूचना पढ़ें", "Read the privacy notice about your details")}</a></p></section>'''

# ---------------------------------------------------------------- concern
concern = h1("शिकायत दर्ज करें", "Raise a concern") + f'''
<p>{bi("अगर आपको इस साइट, हमारे किसी लेख या वीडियो, हमारे काम, या हमारे नाम पर किसी दुरुपयोग से जुड़ी शिकायत है, तो यहाँ लिखें।", "If you have a complaint about this site, one of our articles or videos, our work, or misuse of our name, write it here.")}</p>
<p>{bi("हम पहले आपकी शिकायत पढ़ेंगे, ज़रूरत के अनुसार कार्रवाई करेंगे और मदद करने की कोशिश करेंगे। हम कोई गारंटी या समय-सीमा का वादा नहीं कर सकते।", "We will first read your complaint, take action as needed, and try to help. We cannot promise any result or timeline.")}</p>
<section aria-labelledby="cn-money"><h2 id="cn-money">{bi("पैसे की ठगी हो जाए तो", "If you have lost money")}</h2>
<p>{bi("तुरंत अपने बैंक को बताएं, 1930 पर कॉल करें और", "Tell your bank at once, call 1930 and file a report at")} <a href="https://cybercrime.gov.in" rel="noopener">cybercrime.gov.in</a> {bi("पर शिकायत दर्ज करें। हम पैसे वापस नहीं दिला सकते और पुलिस का काम नहीं कर सकते।", ". We cannot recover money and we cannot act as the police.")}</p>
<p><a href="../scam-steps/">{bi("पूरे 6 कदम: ठगी हो जाए तो क्या करें", "All 6 steps: what to do after a scam")}</a></p></section>
<section aria-labelledby="cn-form"><h2 id="cn-form">{bi("शिकायत का फ़ॉर्म", "Concern form")}</h2>
''' + fs_note() + f'''
''' + fs_form("concernform", "MWI site - Concern",
    f_input("c", "name", "आपका नाम (ज़रूरी)", "Your name (required)", ac="name") + '\n' +
    f_input("c", "email", "ईमेल (ज़रूरी)", "Email (required)", typ="email", ac="email") + '\n' +
    f_input("c", "phone", "फ़ोन नंबर (चाहें तो)", "Phone number (optional)", typ="tel", req=False, ac="tel") + '\n' +
    f'<p><label for="c-type">{bi("शिकायत किस बारे में है (ज़रूरी)", "What is the concern about (required)")}</label>\n'
    '<select id="c-type" name="type" required>'
    '<option value="">चुनें / Choose</option>'
    '<option value="Site problem">साइट पर दिक्कत / Problem on the site</option>'
    '<option value="Accessibility problem">एक्सेसिबिलिटी की दिक्कत / Accessibility problem</option>'
    '<option value="Mistake in content">लेख या वीडियो में गलती / Mistake in an article or video</option>'
    '<option value="Misuse of our name">हमारे नाम पर दुरुपयोग या ठगी / Misuse of our name or fraud</option>'
    '<option value="Other">कुछ और / Something else</option>'
    '</select></p>\n' +
    f_textarea("c", "message", "अपनी बात लिखें (ज़रूरी)", "Write your message (required)", rows=5)) + f'''
<p>{bi("गोपनीयता: आपकी जानकारी सिर्फ़ इस शिकायत पर विचार करने और आपसे संपर्क करने के लिए इस्तेमाल होगी, और आपकी सहमति के बिना किसी और को नहीं दी जाएगी, सिवाय इसके कि कानून के अनुसार ज़रूरी हो।", "Privacy: your details are used only to consider this concern and to contact you, and will not be given to anyone else without your consent, except where the law requires it.")}</p></section>'''

# ---------------------------------------------------------------- news
post_items = ""
for iso, thi, ten, url in POSTS:
    post_items += f'<article><h3><a href="{url}" rel="noopener">{bi(thi, ten)}</a></h3><p>{bi("तारीख: " + date_hi(iso) + "। स्रोत: हमारा ब्लॉग।", "Date: " + date_en(iso) + ". Source: our blog.")}</p></article>\n'

news = h1("समाचार और अपडेट", "News and updates") + f'''
<p>{bi("यहाँ हम अपने नए लेख और अपडेट रखते हैं। हर लेख के साथ तारीख और स्रोत का लिंक है।", "Here we list our own new articles and updates. Every item has its date and a link to the source.")}</p>
<p>{bi("हम किसी दूसरी जगह की खबर को अपनी नहीं बताते। अगर कभी किसी और की खबर लिखें, तो उसके साथ स्रोत का नाम और तारीख लिखी होगी।", "We never present someone else's news as our own. If we ever write about news from elsewhere, we will name the source and the date.")}</p>
<section aria-labelledby="n-blog"><h2 id="n-blog">{bi("ब्लॉग पर नए लेख", "New articles on the blog")}</h2>
{post_items}
<p>{ext(BLOG, "ब्लॉग पर सभी लेख देखें", "See all articles on the blog")}</p></section>
<section aria-labelledby="n-yt"><h2 id="n-yt">{bi("YouTube पर वीडियो", "Videos on YouTube")}</h2>
<p>{bi("वीडियो के नाम, तारीख और संख्या YouTube चैनल पर दिखती है।", "Titles, dates and numbers of videos are shown on the YouTube channel.")}</p>
<p>{ext(YT, "YouTube चैनल खोलें", "Open the YouTube channel")}</p></section>'''

# ---------------------------------------------------------------- reports
reports = h1("रिपोर्टें", "Reports") + f'''
<p>{bi("यहाँ हम अपनी प्रकाशित रिपोर्टें और गाइड रखते हैं, और बताते हैं कि शिकायतों का क्या हुआ।", "Here we list our published reports and guides, and say what happened to complaints we received.")}</p>
<section aria-labelledby="r-sum"><h2 id="r-sum">{bi("शिकायतों का सारांश", "Complaint summary")}</h2>
<p>{bi("यहाँ सिर्फ़ श्रेणी के अनुसार कुल संख्या दिखाई जाएगी। किसी का नाम, संपर्क या कहानी कभी नहीं दिखाई जाएगी।", "Only totals by category are shown here. No name, contact or story is ever shown.")}</p>
<p>{bi("अभी हमारे पास दिखाने लायक कोई सारांश नहीं है। हम कोई संख्या नहीं गढ़ते। जब असली शिकायतें मिलेंगी और उनसे किसी की पहचान नहीं होगी, तभी कुल संख्या यहाँ जोड़ी जाएगी।", "We have no summary to show yet. We do not make up numbers. Totals will be added here only when real complaints exist and nobody can be identified from them.")}</p>
<p><a href="../concern/">{bi("शिकायत दर्ज करने का पन्ना", "The page to raise a concern")}</a></p></section>
<section aria-labelledby="r-pub"><h2 id="r-pub">{bi("प्रकाशित गाइड और रिपोर्ट", "Published guides and reports")}</h2>
<p>{bi("अभी अलग से कोई वार्षिक रिपोर्ट प्रकाशित नहीं हुई है। हमारी गाइड ब्लॉग पर हैं और हर लेख के साथ तारीख और स्रोत लिखा है।", "No separate annual report has been published yet. Our guides are on the blog, and each article shows its date and sources.")}</p>
<ul>
<li>{ext(P("credit-card-limit-increase-scam.html")[3], P("credit-card-limit-increase-scam.html")[1], P("credit-card-limit-increase-scam.html")[2])} — {date_hi(P("credit-card-limit-increase-scam.html")[0])} / {date_en(P("credit-card-limit-increase-scam.html")[0])}</li>
<li>{ext(P("digital-gold-scam.html")[3], P("digital-gold-scam.html")[1], P("digital-gold-scam.html")[2])} — {date_hi(P("digital-gold-scam.html")[0])} / {date_en(P("digital-gold-scam.html")[0])}</li>
<li>{ext(P("public-wifi-evil-twin-fake-file-share-apk.html")[3], P("public-wifi-evil-twin-fake-file-share-apk.html")[1], P("public-wifi-evil-twin-fake-file-share-apk.html")[2])} — {date_hi(P("public-wifi-evil-twin-fake-file-share-apk.html")[0])} / {date_en(P("public-wifi-evil-twin-fake-file-share-apk.html")[0])}</li>
</ul>
<p>{ext(BLOG, "ब्लॉग पर सारे लेख", "All articles on the blog")}</p></section>
<section aria-labelledby="r-rule"><h2 id="r-rule">{bi("आँकड़ों का नियम", "Our rule about numbers")}</h2>
<p>{bi("जो भी आँकड़ा हम लिखेंगे, उसका स्रोत साथ लिखा होगा। बिना स्रोत कोई संख्या नहीं।", "Any number we write will come with its source. No number without a source.")}</p></section>'''

# ---------------------------------------------------------------- rights
rights = h1("अधिकार और शिकायत के लिंक", "Rights and complaint links") + f'''
<p>{bi("यह पन्ना दिव्यांगजनों के अधिकारों की सामान्य जानकारी और आधिकारिक शिकायत लिंक के लिए है। यह कानूनी सलाह नहीं है। किसी भी मामले में योग्य व्यक्ति या आधिकारिक वेबसाइट से पूरी जानकारी लें।", "This page gives general information on the rights of persons with disabilities and links to official complaint channels. It is not legal advice. For any case, get full details from a qualified person or the official website.")}</p>
<section aria-labelledby="r-act"><h2 id="r-act">{bi("दिव्यांगजन अधिकार कानून, 2016 में क्या है", "What the disability rights law of 2016 says")}</h2>
<p>{bi("भारत में दिव्यांगजन अधिकार अधिनियम, 2016 (RPwD Act) दिव्यांगजनों के अधिकारों की मुख्य ज़मीन है। इसमें मुख्य बातें ये हैं:", "In India, the Rights of Persons with Disabilities Act, 2016 (RPwD Act) is the main law for the rights of persons with disabilities. Its main points are:")}</p>
<ul>
<li>{bi("21 तरह की दिव्यांगताएँ कानून में मानी जाती हैं।", "21 types of disabilities are recognised in the law.")}</li>
<li>{bi("बराबरी का अधिकार और भेदभाव से सुरक्षा।", "The right to equality and protection from discrimination.")}</li>
<li>{bi("स्कूल, कॉलेज, नौकरी और सार्वजनिक जगहों पर उचित सुविधा (reasonable accommodation), जैसे स्क्रीन रीडर, ब्रेल या रैंप।", "Reasonable accommodation in schools, colleges, jobs and public places, such as a screen reader, braille or a ramp.")}</li>
<li>{bi("सरकारी नौकरियों में 4 प्रतिशत आरक्षण।", "4 percent reservation in government jobs.")}</li>
<li>{bi("उच्च शिक्षा संस्थानों में 5 प्रतिशत आरक्षण।", "5 percent reservation in higher education institutions.")}</li>
<li>{bi("6 से 18 साल के दिव्यांग बच्चों को मुफ्त शिक्षा।", "Free education for children with disabilities aged 6 to 18.")}</li>
<li>{bi("UDID कार्ड और दिव्यांगता प्रमाण पत्र।", "UDID card and disability certificate.")}</li>
<li>{bi("वेबसाइटों और सार्वजनिक सेवाओं तक पहुँच।", "Access to websites and public services.")}</li>
<li>{bi("शिकायत करने का अधिकार, जिसमें दिव्यांगजन मुख्य आयुक्त कार्यालय शामिल है।", "The right to complain, including to the Office of the Chief Commissioner for Persons with Disabilities.")}</li></ul>
<p>{bi("पूरा कानून और नियम आधिकारिक वेबसाइटों पर पढ़ें।", "Read the full law and rules on the official websites.")}</p></section>
<section aria-labelledby="r-links"><h2 id="r-links">{bi("आधिकारिक लिंक", "Official links")}</h2>
<p>{bi("ये सिर्फ़ आधिकारिक वेबसाइटों के लिंक हैं। हमने 30 दिसंबर 2026 को हर लिंक खोलकर देखा कि वह चल रहा है। हम इन दफ़्तरों का हिस्सा नहीं हैं और किसी नतीजे का वादा नहीं कर सकते।", "These are links to official websites only. On 30 December 2026 we opened each link and saw that it works. We are not part of these offices and cannot promise any result.")}</p>
<ul>
<li>{ext("https://ccdisabilities.nic.in/", "दिव्यांगजन मुख्य आयुक्त कार्यालय", "Office of the Chief Commissioner for Persons with Disabilities")} — ccdisabilities.nic.in</li>
<li>{ext("https://disabilityaffairs.gov.in/", "दिव्यांगजन सशक्तिकरण विभाग (DEPwD)", "Department of Empowerment of Persons with Disabilities (DEPwD)")} — disabilityaffairs.gov.in</li>
<li>{ext("https://www.pgportal.gov.in/", "सार्वजनिक शिकायत पोर्टल (CPGRAMS)", "Public grievance portal (CPGRAMS)")} — pgportal.gov.in</li>
<li>{ext("https://swavlambancard.gov.in/", "यूडीआईडी पोर्टल", "UDID portal")} — swavlambancard.gov.in</li>
<li>{ext("https://www.railmadad.indianrailways.gov.in/", "रेल मदद (भारतीय रेल शिकायत)", "RailMadad (Indian Railways grievance system)")} — railmadad.indianrailways.gov.in</li>
<li>{ext("https://sugamyabharat.gov.in/", "सुगम्य भारत अभियान", "Accessible India Campaign")} — sugamyabharat.gov.in</li></ul>
<p>{bi("आधिकारिक पते के अंत में .gov.in या .nic.in होता है। किसी भी साइट पर अपना पासवर्ड या OTP किसी और को न बताएं।", "Official addresses end in .gov.in or .nic.in. Never give your password or OTP to anyone on any site.")}</p></section>
<section aria-labelledby="r-cyber"><h2 id="r-cyber">{bi("पैसे की ठगी और साइबर शिकायत", "Money fraud and cyber complaints")}</h2>
<p>{bi("पैसे की ठगी हो जाए तो तुरंत बैंक को बताएं, 1930 पर कॉल करें और", "If money has been taken fraudulently, tell your bank at once, call 1930 and file a complaint at")} <a href="https://cybercrime.gov.in" rel="noopener">cybercrime.gov.in</a>.</p></section>'''

# ---------------------------------------------------------------- study
study = h1("पढ़ाई और सीखने की सामग्री", "Study and learning") + f'''
<p>{bi("नीचे स्क्रीन रीडर, कंप्यूटर, प्रोग्रामिंग, किताबें और साइबर सुरक्षा कोर्स की सामग्री है। हर चीज़ के साथ लिखा है कि उससे क्या मिलेगा और वह किसके लिए है।", "Here you will find material on screen readers, computers, programming, books and a cyber safety course. Each item says what you will get from it and who it is for.")}</p>
<p><a href="../start/">{bi("कहाँ से शुरू करें", "Where to start")}</a> &middot; <a href="../basics/">{bi("NVDA और TalkBack की शुरुआत", "NVDA and TalkBack basics")}</a> &middot; <a href="../pdf/">{bi("PDF पढ़ने लायक कैसे बनाएँ", "How to make a PDF readable")}</a></p>
<section aria-labelledby="st-sr"><h2 id="st-sr">{bi("स्क्रीन रीडर की बुनियाद", "Screen reader basics")}</h2><ul>
<li><h3>{bi("NVDA डाउनलोड", "NVDA download")}</h3><p>{bi("Windows के लिए मुफ़्त स्क्रीन रीडर। पेज पर Download लिंक से सेटअप फ़ाइल मिलती है। शुरुआती लोगों के लिए।", "A free screen reader for Windows. The page has a Download link for the setup file. For beginners.")}</p><p>{ext("https://www.nvaccess.org/download/", "NVDA डाउनलोड करें (nvaccess.org)", "Download NVDA (nvaccess.org)")}</p></li>
<li><h3>{bi("NVDA के 10 ज़रूरी कीस्ट्रोक", "10 essential NVDA keystrokes")}</h3><p>{bi("रोज़ काम आने वाले 10 शॉर्टकट: मेन्यू, हेडिंग, लिंक, टेबल, फ़ोकस मोड। शुरुआती के लिए, 5 मिनट में पढ़ें।", "10 shortcuts you will use every day: menu, headings, links, tables and focus mode. For beginners, a 5 minute read.")}</p><p><a href="#nvda-keys">{bi("10 कीस्ट्रोक की सूची देखें", "See the list of 10 keystrokes")}</a></p></li>
<li><h3>{bi("TalkBack बेसिक्स", "TalkBack basics")}</h3><p>{bi("Android फ़ोन पर TalkBack चालू करना और बुनियादी gesture। शुरुआती के लिए।", "Turning on TalkBack on an Android phone and the basic gestures. For beginners.")}</p><p><a href="#talkback">{bi("TalkBack बेसिक्स देखें", "See TalkBack basics")}</a></p></li></ul></section>
<section aria-labelledby="st-video"><h2 id="st-video">{bi("वीडियो", "Videos")}</h2><ul>
<li><h3>{bi("NVDA Remote: फ़ोन से लैपटॉप चलाएँ", "NVDA Remote: control your laptop from your phone")}</h3><p>{bi("Android फ़ोन से आवाज़ के कमांड से लैपटॉप चलाना और NVDA Remote की सेटिंग। 22 जुलाई 2026। शुरुआती और मध्यम।", "Controlling a laptop from an Android phone with voice commands and setting up NVDA Remote. 22 July 2026. Beginner to intermediate.")}</p><p>{ext("https://www.youtube.com/watch?v=Y-SWk5WTzAg", "YouTube: NVDA Remote गाइड", "YouTube: NVDA Remote guide")}</p></li>
<li><h3>{bi("USB ड्राइव फ़ॉर्मेट करना", "Formatting a USB drive")}</h3><p>{bi("Windows में पेन ड्राइव फ़ॉर्मेट करना और FAT32, NTFS और exFAT में फ़र्क। 20 सितंबर 2025। शुरुआती।", "Formatting a pen drive in Windows and the difference between FAT32, NTFS and exFAT. 20 September 2025. For beginners.")}</p><p>{ext("https://www.youtube.com/watch?v=865OQQFdpfs", "YouTube: USB ड्राइव फ़ॉर्मेट", "YouTube: format a USB drive")}</p></li>
<li><h3>{bi("Python Part 1: शुरुआत", "Python Part 1: getting started")}</h3><p>{bi("Python प्रोग्रामिंग की शुरुआत। 25 अगस्त 2025। शुरुआती।", "An introduction to Python programming. 25 August 2025. For beginners.")}</p><p>{ext("https://www.youtube.com/watch?v=akyXyGpcAFM", "YouTube: Python Part 1", "YouTube: Python Part 1")}</p></li>
<li><h3>{bi("Python Part 2: Variables और input", "Python Part 2: variables and input")}</h3><p>{bi("Python में Variables और input() फ़ंक्शन। 11 सितंबर 2025। Python Part 1 देखने के बाद।", "Variables and the input() function in Python. 11 September 2025. After watching Python Part 1.")}</p><p>{ext("https://www.youtube.com/watch?v=_AgeMdN9Uys", "YouTube: Python Part 2", "YouTube: Python Part 2")}</p></li></ul>
<p>{ext(YT, "YouTube चैनल पर और वीडियो", "More videos on the YouTube channel")}</p></section>
<section aria-labelledby="st-books"><h2 id="st-books">{bi("किताबें", "Books")}</h2><ul>
<li><h3>{bi("Sugamya Pustakalaya", "Sugamya Pustakalaya")}</h3><p>{bi("सुलभ किताबों की भारत की सबसे बड़ी लाइब्रेरी, TCS, DAISY Forum of India और NIEPVD की पहल। सदस्यता के लिए आम तौर पर दिव्यांगता का प्रमाण पत्र चाहिए।", "India's largest library of accessible books, an initiative of TCS, the DAISY Forum of India and NIEPVD. Membership usually needs a disability certificate.")}</p><p>{ext("https://sugamyapustakalaya.org", "Sugamya Pustakalaya खोलें", "Open Sugamya Pustakalaya")}</p></li>
<li><h3>{bi("NCERT की किताबें", "NCERT books")}</h3><p>{bi("कक्षा 9 से 12 की किताबें, आधिकारिक और मुफ़्त।", "Books for classes 9 to 12, official and free.")}</p><p>{ext("https://ncert.nic.in", "NCERT की वेबसाइट खोलें", "Open the NCERT website")}</p></li></ul></section>
<section aria-labelledby="st-cyber"><h2 id="st-cyber">{bi("साइबर सुरक्षा कोर्स: पाठ 1", "Cyber safety course: Lesson 1")}</h2>
<p>{bi("पाठ 1 में तीन लेख हैं: Phishing, Malware और OTP Scam। तीनों पढ़ने के बाद अगला पाठ पढ़ें। सारे लेख भी एक जगह हैं: ", "Lesson 1 has three articles: phishing, malware and OTP scams. Read all three before the next lesson. All articles are also in one place: ")}<a href="../articles/">{bi("सभी लेख", "all articles")}</a>.</p>
<ul>
{card("Phishing क्या है?", "What is phishing?", "नकली लिंक और संदेशों को पहचानने के तरीके। शुरुआती।", "How to spot fake links and messages. For beginners.", P("phishing-online-fraud.html")[3])}
{card("Malware क्या है?", "What is malware?", "Malware के प्रकार और बचने के तरीके। शुरुआती।", "Types of malware and how to stay safe. For beginners.", P("malware-kya-hai-types-aur-bachne-ke-tarike.html")[3])}
{card("OTP Scam के 20 तरीके", "20 OTP scams", "OTP ठगी के 20 आम तरीके और उनसे बचाव। शुरुआती।", "20 common OTP scams and how to avoid them. For beginners.", P("otp-scam-20.html")[3])}</ul></section>
<section aria-labelledby="nvda-keys"><h2 id="nvda-keys">{bi("NVDA के 10 ज़रूरी कीस्ट्रोक", "10 essential NVDA keystrokes")}</h2>
<p>{bi("ये NVDA के डिफ़ॉल्ट कीस्ट्रोक हैं। NVDA की के रूप में Insert या Caps Lock दोनों चलते हैं; नीचे Insert लिखा है। बदलना हो तो NVDA Settings में Input Gestures खोलें।", "These are NVDA's default keystrokes. Either Insert or Caps Lock works as the NVDA key; Insert is written below. To change them, open Input Gestures in NVDA Settings.")}</p><ul>
<li><strong>Insert + N</strong> — {bi("NVDA मेन्यू खोलें (Settings, Tools, Help)।", "Open the NVDA menu (Settings, Tools, Help).")}</li>
<li><strong>Insert + 1</strong> — {bi("इनपुट हेल्प चालू करें; अब कोई भी key दबाएँ तो NVDA बताता है वह क्या करती है।", "Turn on input help; now press any key and NVDA tells you what it does.")}</li>
<li><strong>Insert + Space</strong> — {bi("ब्राउज़ मोड और फ़ोकस मोड के बीच बदलें; फ़ॉर्म भरने या टाइप करने के लिए फ़ोकस मोड।", "Switch between browse mode and focus mode; use focus mode to fill forms or type.")}</li>
<li><strong>H</strong> — {bi("अगला हेडिंग; Shift + H से पिछला। 1 से 6 दबाने पर उस लेवल का हेडिंग।", "Next heading; Shift + H goes back. Press 1 to 6 for a heading of that level.")}</li>
<li><strong>K</strong> — {bi("अगला लिंक; Shift + K से पिछला लिंक।", "Next link; Shift + K goes to the previous link.")}</li>
<li><strong>T</strong> — {bi("अगली टेबल; Shift + T से पिछली टेबल।", "Next table; Shift + T goes to the previous table.")}</li>
<li><strong>D</strong> — {bi("अगला लैंडमार्क (main, navigation जैसे हिस्से); Shift + D से पिछला।", "Next landmark (parts like main or navigation); Shift + D goes back.")}</li>
<li><strong>Insert + T</strong> — {bi("मौजूदा विंडो का टाइटल सुनें।", "Hear the title of the current window.")}</li>
<li><strong>Insert + F7</strong> — {bi("एलिमेंट्स लिस्ट: पेज के सारे लिंक, हेडिंग और फ़ॉर्म फ़ील्ड एक सूची में।", "Elements list: all links, headings and form fields on the page in one list.")}</li>
<li><strong>Insert + Down Arrow</strong> ({bi("लैपटॉप लेआउट में Insert + A", "Insert + A in laptop layout")}) — {bi("यहाँ से आगे का पूरा टेक्स्ट लगातार पढ़ें।", "Read everything from here onwards.")}</li></ul></section>
<section aria-labelledby="talkback"><h2 id="talkback">{bi("TalkBack बेसिक्स", "TalkBack basics")}</h2>
<p>{bi("TalkBack Android फ़ोन का स्क्रीन रीडर है। चालू करने के लिए Settings में Accessibility, फिर TalkBack खोलें और On करें (कुछ फ़ोनों में यह Accessibility के अंदर अलग नाम से हो सकता है)।", "TalkBack is the screen reader on Android phones. To turn it on, open Settings, then Accessibility, then TalkBack, and switch it on (on some phones it may be under a different name inside Accessibility).")}</p><ul>
<li>{bi("अगले item पर जाने के लिए उँगली से दाईं ओर swipe करें; पिछले पर जाने के लिए बाईं ओर swipe करें।", "Swipe right with one finger to move to the next item; swipe left for the previous item.")}</li>
<li>{bi("उँगली स्क्रीन पर रखकर घुमाएँ (explore by touch): जिस पर उँगली है वह TalkBack पढ़ता है।", "Drag a finger around the screen (explore by touch): TalkBack reads whatever is under your finger.")}</li>
<li>{bi("खोलने या चुनने के लिए double tap करें; दबाकर रखने के लिए double tap and hold करें।", "Double tap to open or select; double tap and hold for a long press.")}</li>
<li>{bi("स्क्रीन ऊपर-नीचे या दाएँ-बाएँ स्क्रॉल करने के लिए दो उँगलियों से swipe करें।", "Swipe with two fingers to scroll up, down, left or right.")}</li>
<li>{bi("पढ़ना रोकने या फिर शुरू करने के लिए दो उँगलियों से tap करें।", "Two-finger tap to pause or resume speech.")}</li>
<li>{bi("TalkBack मेन्यू खोलने के लिए नीचे फिर दाएँ swipe करें, या तीन उँगलियों से tap करें।", "To open the TalkBack menu, swipe down then right, or tap with three fingers.")}</li>
<li>{bi("Home जाने के लिए ऊपर फिर बाएँ swipe करें; Back के लिए नीचे फिर बाएँ; हाल की apps के लिए बाएँ फिर ऊपर।", "To go Home, swipe up then left; for Back, swipe down then left; for recent apps, swipe left then up.")}</li></ul>
<p>{ext("https://support.google.com/accessibility/android", "Google की TalkBack मदद (आधिकारिक)", "Official Google TalkBack help")}</p></section>
<section aria-labelledby="st-help"><h2 id="st-help">{bi("पढ़ाई में मदद", "Help with studies")}</h2>
<p>{bi("अगर आपकी पढ़ाई में मदद चाहिए, या आप किसी की पढ़ाई में मदद करना चाहते हैं, तो जुड़ें पन्ने पर सहायक (Helper) के रूप में लिखें। हम मिलान की कोशिश करेंगे। मिलान या किसी नतीजे की गारंटी नहीं है।", "If you need help with your studies, or want to help someone with theirs, write on the Join page as a Helper. We will try to match people. We do not guarantee a match or any result.")}</p>
<p><a href="../join/">{bi("जुड़ें पन्ना", "Join page")}</a></p></section>
<section aria-labelledby="st-safe"><h2 id="st-safe">{bi("सुरक्षा सुझाव", "Safety tips")}</h2><ul>
<li>{bi("यह मदद मुफ्त है। कोई भी पैसे, उपहार, OTP, पासवर्ड या बैंक की जानकारी न माँगे और न दे।", "This help is free. Nobody may ask for or give money, gifts, an OTP, a password or bank details.")}</li>
<li>{bi("केवल 18 वर्ष या उससे ज़्यादा उम्र के लोग स्वयंसेवक बन सकते हैं। 18 से कम उम्र के छात्र माता-पिता या अभिभावक की जानकारी और मदद से ही जुड़ें।", "Only people aged 18 or older can volunteer. Students under 18 should join only with a parent or guardian knowing and helping.")}</li>
<li>{bi("बातचीत समूह या सार्वजनिक चैनल में रखें। बच्चों के साथ अकेली निजी बातचीत न करें।", "Keep conversations in a group or a public channel. Do not hold one-to-one private chats with children.")}</li>
<li>{bi("अपना पता, स्कूल, फ़ोटो या निजी जानकारी साझा न करें।", "Do not share your address, school, photos or private details.")}</li>
<li>{bi("कुछ भी अजीब या असुरक्षित लगे तो बात रोक दें और हमें ईमेल करें।", "If anything feels strange or unsafe, stop and email us.")}</li></ul></section>'''

# ---------------------------------------------------------------- privacy
privacy = h1("गोपनीयता सूचना", "Privacy notice") + f'''
<p>{bi("हम कुकी और analytics नहीं लगाते। फ़ॉर्म का डेटा सीधे हमारे ईमेल पर आता है और 30 दिन में मिटा दिया जाता है। पूरी बात नीचे है।", "We do not use cookies or analytics. Form data comes straight to our email and is deleted within 30 days. The full details are below.")}</p>
<p>{bi("अंतिम अपडेट:", "Last updated:")} {bi("30 दिसंबर 2026", "30 December 2026")}</p>
<p>{bi("यह सूचना बताती है कि यह वेबसाइट और इसके फ़ॉर्म कौन सा निजी डेटा लेते हैं, क्यों लेते हैं, और आप उसके बारे में क्या कर सकते हैं। हम भारत के डिजिटल व्यक्तिगत डेटा संरक्षण अधिनियम, 2023 के सिद्धांतों पर चलने की कोशिश करते हैं।", "This notice explains what personal data this website and its forms collect, why, and what you can do about it. We try to follow the principles of India's Digital Personal Data Protection Act, 2023.")}</p>
<section aria-labelledby="p1"><h2 id="p1">{bi("हम कौन हैं", "Who we are")}</h2>
<p>{bi("Mysterious World of Internet एक शैक्षिक प्रोजेक्ट है, जिसे Shyam Choudhary चलाते हैं। संपर्क:", "Mysterious World of Internet is an educational project run by Shyam Choudhary. Contact:")} <a href="mailto:{MAIL}">{MAIL}</a></p></section>
<section aria-labelledby="p2"><h2 id="p2">{bi("हम क्या लेते हैं", "What we collect")}</h2>
<ul>
<li>{bi("साइट देखना: हम खाते, विज्ञापन या एनालिटिक्स इस्तेमाल नहीं करते और कुकीज़ नहीं लगाते। साइट GitHub Pages पर चलती है, जो सेवा चलाने के हिस्से के रूप में आपका IP पता लॉग कर सकती है।", "Browsing this site: we do not use accounts, advertising or analytics, and we do not set cookies. The site is hosted on GitHub Pages, which may log your IP address as part of running the service.")}</li>
<li>{bi("आपके डिवाइस पर सेटिंग: डार्क मोड, एनिमेशन बंद और भाषा की पसंद आपके अपने ब्राउज़र में (local storage) रहती है। वह डिवाइस से बाहर नहीं जाती।", "Settings on your device: dark mode, stop animation and your language choice are saved in your own browser (local storage). They never leave your device.")}</li>
<li>{bi("संपर्क, सुझाव, जुड़ें (Join) और शिकायत (Concern) फ़ॉर्म: हमें आपका नाम (ज़रूरी), ईमेल पता (ज़रूरी), फ़ोन नंबर (चाहें तो) और आपका लिखा संदेश मिलता है; जुड़ें और शिकायत फ़ॉर्म में आपकी चुनी हुई भूमिका या श्रेणी भी। दूसरों की निजी जानकारी न लिखें, और पासवर्ड, OTP, PIN, कार्ड नंबर या आधार नंबर कभी न भेजें।", "Contact, Feedback, Join and Concern forms: we receive your name (required), email address (required), phone number (optional) and the message you write; Join and Concern forms also include the role or category you choose. Do not include other people's personal details, and never send passwords, OTPs, PINs, card numbers or Aadhaar numbers.")}</li>
<li>{bi("फ़ॉर्म कैसे भेजा जाता है: ये फ़ॉर्म एक तीसरी फ़ॉर्म सेवा (third-party form service) के ज़रिए भेजे जाते हैं। आपके भरे हुए खाने उस सेवा के सर्वर से गुज़रकर हमारे ईमेल पते पर पहुँचते हैं। उस सेवा की अपनी गोपनीयता नीति लागू होती है; हम उसकी सामग्री या विज्ञापन नियंत्रित नहीं करते। पहली बार भेजने पर वह सेवा साइट के ईमेल पते पर सत्यापन (verification) ईमेल भेज सकती है, जिसे साइट का संचालक खोलकर पुष्टि करता है।", "How forms are sent: these forms are sent through a third-party form service. What you fill in passes through that service's server and reaches our email address. That service's own privacy policy applies to how it runs; we do not control its content or advertising. On the first submission, that service may send a verification email to the site's email address, which the operator opens to confirm.")}</li>
</ul></section>
<section aria-labelledby="p3"><h2 id="p3">{bi("हम क्यों लेते हैं", "Why we collect it")}</h2>
<p>{bi("आपका संदेश पढ़ने, आपके कहने पर जवाब देने, साइट की गलतियाँ सुधारने, नए विषय तय करने और जुड़ने या शिकायत के अनुरोध पर विचार करने के लिए। हम इसे विज्ञापन के लिए इस्तेमाल नहीं करते, बेचते नहीं और किसी और को नहीं देते। अपवाद: कानून माँगे, या गैरकानूनी उपयोग मिले, तब हम कानून के अनुसार पुलिस या दूसरे अधिकारियों को दे सकते हैं।", "To read your message, reply if you asked, fix problems on the site, decide on new topics, and consider a request to join or a concern. We do not use it for advertising, do not sell it and do not give it to anyone else. Exception: if the law requires it, or we find unlawful use, we may give it to the police or other authorities as the law allows.")}</p></section>
<section aria-labelledby="p4"><h2 id="p4">{bi("आपकी सहमति", "Your consent")}</h2>
<p>{bi("हर फ़ॉर्म में सहमति वाला बॉक्स और 'मेरी जानकारी सही है' वाला बॉक्स टिक करके ही भेजें। नाम और ईमेल पता ज़रूरी हैं ताकि हम जवाब दे सकें; फ़ोन नंबर देना आपकी मर्ज़ी है। सहमति बॉक्स यह पुष्टि करता है कि आपकी जानकारी एक तीसरी फ़ॉर्म सेवा के ज़रिए हमारे ईमेल पर भेजने की आपने अनुमति दी है। 'मेरी जानकारी सही है' बॉक्स यह पुष्टि करता है कि आपने जो जानकारी भरी है वह सही है। आप कभी भी हमें ईमेल करके सहमति वापस ले सकते हैं; इससे पहले किए गए काम पर असर नहीं पड़ता, पर हम आपका डेटा इस्तेमाल करना बंद कर देंगे और उसे मिटा देंगे।", "Tick both the consent box and the 'My details are correct' box in every form before sending it. Name and email address are required so we can reply; phone number is optional. The consent box confirms that you allow your details to be sent to our email through a third-party form service. The 'My details are correct' box confirms that the information you filled in is correct. You can withdraw your consent at any time by emailing us; this does not affect what was done before, but we will stop using your data and delete it.")}</p></section>
<section aria-labelledby="p5"><h2 id="p5">{bi("कौन देख सकता है", "Who can see it")}</h2>
<p>{bi("सभी फ़ॉर्म (संपर्क, सुझाव, जुड़ें, शिकायत) एक तीसरी फ़ॉर्म सेवा के ज़रिए इस प्रोजेक्ट के Gmail खाते shyamchoudhary496@gmail.com पर आते हैं और उन्हें सिर्फ़ संचालक (Shyam Choudhary) खोलता है। वह सेवा हमारा फ़ॉर्म सेवा प्रदाता है और उसकी अपनी गोपनीयता नीति लागू होती है; हमारा Google खाता ईमेल मिलने और रखने के लिए इस्तेमाल होता है, जिस पर Google की नीति लागू होती है।", "All forms (Contact, Feedback, Join, Concern) reach this project's Gmail account shyamchoudhary496@gmail.com through a third-party form service, and only the operator (Shyam Choudhary) opens them. That service acts as our form service provider, and its own privacy policy applies; our Google account is used to receive and keep the email, under Google's policy.")}</p></section>
<section aria-labelledby="p6"><h2 id="p6">{bi("कितने समय तक रखते हैं", "How long we keep it")}</h2>
<p>{bi("हम जवाब जितने समय तक ज़रूरी है, उतने समय तक रखते हैं; फिर मिटा देते हैं। आप कभी भी मिटाने को कह सकते हैं। कानून रखने को न कहे तो हम 30 दिन में मिटा देंगे।", "We keep a message only as long as we need it to reply or look into it, then delete it. You may ask us to delete it at any time. Unless a law requires us to keep it, we will delete it within 30 days.")}</p></section>
<section aria-labelledby="p7"><h2 id="p7">{bi("आपके अधिकार", "Your rights")}</h2>
<p>{bi("आप हमसे जान सकते हैं कि हमारे पास आपका कौन सा डेटा है, उसे सुधरवा सकते हैं, मिटवा सकते हैं, सहमति वापस ले सकते हैं, या किसी को अपनी ओर से ये अधिकार इस्तेमाल करने को कह सकते हैं। ईमेल करें और बताएं कि कौन सा संदेश आपका है (जैसे तारीख और आपने क्या लिखा था)। हम जल्द जवाब देंगे। संतुष्ट न हों तो डेटा संरक्षण बोर्ड (Data Protection Board of India) में शिकायत कर सकते हैं, जब वह शिकायतें लेना शुरू करे।", "You can ask us what personal data we hold about you, ask us to correct or complete it, ask us to delete it, withdraw your consent, or name someone to use these rights for you. Email us and say which message is yours (for example the date and what you wrote). We will answer as soon as we can. If you are not satisfied, you may complain to the Data Protection Board of India once it is open for complaints.")}</p></section>
<section aria-labelledby="p8"><h2 id="p8">{bi("बच्चे", "Children")}</h2>
<p>{bi("फ़ॉर्म 18 वर्ष या उससे ज़्यादा उम्र के लोगों के लिए हैं। अगर आपकी उम्र 18 से कम है, तो माता-पिता या अभिभावक से संदेश भिजवाएँ। हम माता-पिता की सहमति के बिना बच्चों का डेटा जानबूझकर नहीं लेते।", "The forms are meant for people aged 18 or older. If you are under 18, please ask a parent or guardian to send the message for you. We do not knowingly collect data from children without a parent's consent.")}</p></section>
<section aria-labelledby="p9"><h2 id="p9">{bi("बाहरी लिंक और सेवाएँ", "Outside links and services")}</h2>
<p>{bi("ब्लॉग (Blogger), YouTube, Instagram और LinkedIn हमारे नहीं, उन कंपनियों के प्लेटफ़ॉर्म हैं और वहाँ उनकी अपनी नीतियाँ लागू होती हैं। सरकारी साइटों के लिंक भी उन्हीं की हैं।", "The blog (Blogger), YouTube, Instagram and LinkedIn are platforms of those companies, not ours, and their own policies apply there. Links to government sites belong to those offices.")}</p></section>
<section aria-labelledby="p10"><h2 id="p10">{bi("अनुवाद, सुनें और भाषा", "Translate, Listen and language")}</h2>
<p>{bi("अनुवाद बटन Google Translate खोलता है और उसे उस पेज का पता भेजता है; आगे की बात Google अपनी नीति से संभालता है। सुनें बटन आपके ब्राउज़र की आवाज़ से पढ़ता है और हमें कुछ नहीं भेजता। भाषा की पसंद आपके ब्राउज़र में ही रहती है।", "The Translate button opens Google Translate with the address of the page you are on; Google then handles that request under its own policy. The Listen button reads the page using your browser's own voice and sends nothing to us. Your language choice stays in your browser only.")}</p></section>
<section aria-labelledby="p11"><h2 id="p11">{bi("स्कैम की शिकायत", "Reporting a scam")}</h2>
<p>{bi("हम ठगी की जाँच नहीं कर सकते और पैसे वापस नहीं दिला सकते। पैसे खो जाएँ या खतरा हो, तो 1930 पर कॉल करें,", "We cannot investigate a scam or recover money. If you lost money or are in danger, call 1930, file a report at")} <a href="https://cybercrime.gov.in" rel="noopener">cybercrime.gov.in</a> {bi("पर शिकायत करें, और तुरंत अपने बैंक को बताएं।", "and tell your bank at once.")}</p></section>
<section aria-labelledby="p12"><h2 id="p12">{bi("बदलाव और शिकायत संपर्क", "Changes and grievance contact")}</h2>
<p>{bi("नीति बदलने पर नया संस्करण नई तारीख के साथ इसी पन्ने पर मिलेगा। शिकायत के लिए संपर्क: Shyam Choudhary,", "If we change this notice, the new version will be on this page with a new date. Grievance contact: Shyam Choudhary,")} <a href="mailto:{MAIL}">{MAIL}</a>. {bi("हम 7 दिन में जवाब देने की कोशिश करेंगे।", "We will try to reply within 7 days.")}</p></section>'''

# ---------------------------------------------------------------- terms
terms = h1("नियम और शर्तें", "Terms and conditions") + f'''
<p>{bi("हम कुकी और analytics नहीं लगाते। फ़ॉर्म का डेटा सीधे हमारे ईमेल पर आता है और 30 दिन में मिटा दिया जाता है। पूरी बात नीचे है।", "We do not use cookies or analytics. Form data comes straight to our email and is deleted within 30 days. The full details are below.")}</p>
<p>{bi("अंतिम अपडेट:", "Last updated:")} {bi("30 दिसंबर 2026", "30 December 2026")}</p>
<p>{bi("यह साइट इस्तेमाल करने या फ़ॉर्म भेजने से पहले ये शर्तें पढ़ लें।", "Please read these terms before you use this site or send a form.")}</p>
<section aria-labelledby="t-1"><h2 id="t-1">{bi("1. हम कौन हैं", "1. Who we are")}</h2>
<p>{bi("Mysterious World of Internet एक व्यक्तिगत पहल है, जिसे Shyam Choudhary चलाते हैं। यह पंजीकृत संस्था (NGO, ट्रस्ट या कंपनी) नहीं है और हम किसी पंजीकरण, मान्यता या सरकारी दर्जे का दावा नहीं करते। संपर्क:", "Mysterious World of Internet is a personal initiative run by Shyam Choudhary. It is not a registered organisation (NGO, trust or company) and we do not claim any registration, recognition or government status. Contact:")} <a href="mailto:{MAIL}">{MAIL}</a></p></section>
<section aria-labelledby="t-2"><h2 id="t-2">{bi("2. शर्तें मानना", "2. Accepting these terms")}</h2>
<p>{bi("इस साइट का इस्तेमाल करने या फ़ॉर्म भेजने का मतलब है कि आपने ये शर्तें पढ़ लीं और आप उन्हें मानते हैं। सहमत न हों तो साइट का इस्तेमाल या फ़ॉर्म न भेजें। उम्र 18 वर्ष या उससे ज़्यादा होनी चाहिए। कम उम्र हो तो माता-पिता या कानूनी अभिभावक की सहमति और मदद ज़रूरी है।", "Using this site or sending a form means you have read these terms and accept them. If you do not agree, do not use the site or send a form. You must be 18 or older. If you are younger, a parent or legal guardian must agree and help you.")}</p></section>
<section aria-labelledby="t-3"><h2 id="t-3">{bi("3. सभी के लिए नियम", "3. Terms for everyone")}</h2><ul>
<li>{bi("जुड़ने का मतलब: जुड़ना भाग लेने का अनुरोध है। हम किसी भी अनुरोध को स्वीकार, टाल या मना कर सकते हैं और किसी को भी कभी भी हटा सकते हैं।", "What joining means: joining is a request to take part. We may accept, delay or decline any request, and may remove anyone at any time.")}</li>
<li>{bi("नतीजे का वादा नहीं: हम यह वादा नहीं करते कि हर अनुरोध या शिकायत पूरी होगी, या किसी को कोई मदद, जवाब, नौकरी, लाभ या नतीजा मिलेगा।", "No promise of results: we do not promise that every request or complaint will be fulfilled, or that anyone will get help, an answer, a job, a benefit or an outcome.")}</li>
<li>{bi("पेशेवर सलाह नहीं: यहाँ की कोई बात कानूनी, चिकित्सा, वित्तीय या सरकारी लाभ की सलाह नहीं है। योग्य व्यक्ति से सलाह लें।", "Not professional advice: nothing here is legal, medical, financial or government-benefit advice. Consult a qualified person.")}</li>
<li>{bi("सम्मान से पेश आएं: नफ़रत, गाली-गलौज, परेशान करना, धमकी, भेदभाव, झूठी पहचान, स्पैम, गैरकानूनी सामग्री या किसी के निजी डेटा का दुरुपयोग मना है। भारत के संविधान और कानून का सम्मान करें।", "Behave respectfully: no hate, abuse, harassment, threats, discrimination, false identity, spam, illegal content or misuse of anyone's personal data. Respect the Constitution of India and the law.")}</li>
<li>{bi("मना किया गया उपयोग: इस साइट, फ़ॉर्म या ईमेल का इस्तेमाल धमकी, ठगी, किसी का रूप धरना, नफ़रत, परेशानी, बच्चों से जुड़ी आपत्तिजनक सामग्री, अश्लील सामग्री, साइट में सेंध या नुकसान, वायरस, स्पैम या किसी की निजता के उल्लंघन के लिए न करें। ऐसी चीज़ हमें न भेजें; भेजने वाला खुद ज़िम्मेदार है।", "Prohibited use: do not use this site, its forms or email for threats, fraud, pretending to be someone else, hate, harassment, any sexual content involving children, sexual content, breaking into or damaging the site, viruses, spam, or violating anyone's privacy. Do not send us such material; the sender is responsible for what they send.")}</li>
<li>{bi("जो भेजा जाता है वह सार्वजनिक नहीं होता: फ़ॉर्म से भेजी कोई चीज़ इस साइट पर नहीं दिखती और कोई उपयोगकर्ता दूसरे का डेटा नहीं देख सकता।", "Nothing sent is shown publicly: nothing sent through the forms appears on this site, and no user can see another user's data.")}</li>
<li>{bi("हमारा अधिकार: हम किसी भी संदेश या अनुरोध को अनदेखा, हटा, रोक या मना कर सकते हैं। गैरकानूनी उपयोग मिले तो कानून के अनुसार पुलिस या दूसरे अधिकारियों को बता सकते हैं और ज़रूरी जानकारी रख सकते हैं।", "Our right to act: we may ignore, delete, block or refuse any message or request. If we find unlawful use, we may tell the police or other authorities as the law allows and keep what is needed for that.")}</li>
<li>{bi("जानकारी सच्ची हो: सही जानकारी दें। किसी और की फ़ोटो या दस्तावेज़ न भेजें।", "Your information must be true: give correct details. Do not send anyone else's photo or documents.")}</li>
<li>{bi("बाहरी सामग्री और लिंक: ब्लॉग, YouTube, सोशल मीडिया खाते और सरकारी साइटें उनके मालिकों की हैं, हमारी नहीं। हम उन पर नियंत्रण या गारंटी नहीं रखते।", "Outside content and links: the blog, YouTube, social media accounts and government sites belong to their owners, not us. We do not control or guarantee them.")}</li>
<li>{bi("आपकी सामग्री: आप जो लिखकर या भेजकर देते हैं (सुझाव, सुधार, लेख), उसके बारे में आप पुष्टि करते हैं कि वह आपकी है या आपको भेजने का अधिकार है। आप हमें उसे अपने काम में निःशुल्क इस्तेमाल करने की अनुमति देते हैं, जहाँ ठीक हो वहाँ नाम के साथ। मालिकाना हक़ आपका ही रहता है।", "Your content: if you send us text, feedback, a correction or an article, you confirm it is yours or you have the right to share it. You allow us to use it free of charge in our work, with credit where reasonable. You keep ownership.")}</li>
<li>{bi("सुरक्षा: हमारे ज़रिए किसी को पासवर्ड, बैंक की जानकारी, OTP या आधार नंबर न दें। हम कभी पैसे या ऐसी जानकारी नहीं माँगेंगे। किसी से मिलना या मदद करना अपनी सुरक्षा और समझ पर, सार्वजनिक जगह पर करें।", "Safety: do not give passwords, bank details, OTPs or Aadhaar numbers to anyone through us. We will never ask for money or such details. Meet or help people at your own judgement and risk, in safe public places.")}</li>
<li>{bi("साइट जैसी है वैसी: गलतियाँ हो सकती हैं, साइट बंद या बदल सकती है। कानून जितनी अनुमति देता है, उतनी सीमा तक इससे हुए नुकसान की ज़िम्मेदारी हमारी नहीं।", "Site as it is: there may be mistakes, and the site may stop or change. To the extent the law allows, we are not responsible for loss caused by that.")}</li>
<li>{bi("छोड़ना: आप कभी भी ईमेल करके जुड़ाव खत्म कर सकते हैं। हम भी आपका जुड़ाव कभी भी खत्म कर सकते हैं।", "Ending: you may leave at any time by emailing us. We may end your involvement at any time.")}</li>
<li>{bi("बदलाव: हम ये शर्तें बदल सकते हैं। नई तारीख इस पन्ने पर दिखेगी।", "Changes: we may change these terms. The date of the latest version is shown on this page.")}</li>
<li>{bi("कानून: भारतीय कानून लागू होगा। कोई बात हो तो पहले हमें ईमेल करें, ताकि हम सद्भावना से हल निकाल सकें।", "Law: Indian law applies. If there is an issue, email us first so we can try to settle it in good faith.")}</li></ul></section>
<section aria-labelledby="t-4"><h2 id="t-4">{bi("4. भूमिकाओं की अतिरिक्त शर्तें", "4. Extra terms for each role")}</h2>
<h3>{bi("स्वयंसेवक", "Volunteer")}</h3>
<p>{bi("स्वयंसेवक अपनी मर्ज़ी से समय और मेहनत देता है। वह कर्मचारी, एजेंट या प्रतिनिधि नहीं है। कोई वेतन, मानदेय, लाभ या नौकरी का वादा नहीं। लिखित अनुमति के बिना हमारी ओर से बोल, हस्ताक्षर, पैसे जमा या वादे नहीं किए जा सकते। खर्च पहले लिखित में तय होने पर ही दिए जाएँगे।", "A Volunteer gives time and effort of their own free will. A Volunteer is not an employee, agent or representative. There is no salary, stipend, benefit or job promise. Without written permission, nobody may speak or sign for us, collect money or make promises in our name. Expenses are paid only if agreed in writing before they are incurred.")}</p>
<h3>{bi("सहायक", "Helper")}</h3>
<p>{bi("सहायक दूसरों को, जिनमें दिव्यांगजन भी हैं, मदद, मार्गदर्शन या संपर्क देता है और अपनी ज़िम्मेदारी पर काम करता है। हम किसी सहायक के कौशल, पृष्ठभूमि या सलाह की जाँच या गारंटी नहीं देते। सहायक पैसे या एहसान नहीं माँगेगा, लोगों की बातें गोपनीय रखेगा, चिकित्सा या कानूनी सलाह नहीं देगा, और कोई खतरे में लगे तो हमें तुरंत बताएगा।", "A Helper offers help, guidance or connections to others, including persons with disabilities, and acts on their own responsibility. We do not check or guarantee any Helper's skills, background or advice. A Helper must not ask for money or favours, must keep what people share private, must not give medical or legal advice, and must tell us at once if someone seems to be in danger.")}</p>
<h3>{bi("टेस्टिंग उपयोगकर्ता", "Testing user")}</h3>
<p>{bi("टेस्टिंग उपयोगकर्ता पन्नों, टूल या ऐप को आज़माकर ईमानदार सुझाव देता है। टेस्ट सामग्री अधूरी है और जैसी है वैसी दी जाती है; यह वादा नहीं कि वह चलेगी या ज़रूरी कामों के लिए सुरक्षित है। बिना अनुमति टेस्ट सामग्री बाहर साझा न करें। आप अपने सुझावों को काम सुधारने में इस्तेमाल करने की अनुमति देते हैं।", "A Testing user tries pages, tools or apps and gives honest feedback. Test material is unfinished and given as it is, with no promise that it works or is safe for important tasks. Do not share test material outside without permission. You allow us to use your feedback to improve the work.")}</p>
<h3>{bi("सहयोगी संस्था", "Collaborating organisation")}</h3>
<p>{bi("सहयोगी संस्था आपसी सहमति से हमारे साथ काम करती है। यह साझेदारी, एजेंसी, रोज़गार या किसी का समर्थन नहीं है। बिना लिखित अनुमति कोई पक्ष दूसरे का नाम या लोगो इस्तेमाल नहीं करेगा और उसकी ओर से वादे नहीं करेगा। हम छात्र/व्यक्तिगत पहल हैं और पंजीकृत संस्था नहीं हैं। पहले लिखित सहमति के बिना कोई पैसा नहीं लिया या दिया जाएगा। फ़ॉर्म भरने वाला व्यक्ति पुष्टि करता है कि वह अपनी संस्था की ओर से ऐसा करने के लिए अधिकृत है।", "A collaborating organisation works with us by mutual agreement. This is not a partnership, agency, employment or endorsement. Without written permission, neither side may use the other's name or logo or make promises in the other's name. We are a student and personal initiative, not a registered organisation. No money is taken or paid by either side without written agreement beforehand. The person filling the form confirms they are authorised to do so for their organisation.")}</p></section>
<section aria-labelledby="t-5"><h2 id="t-5">{bi("5. गोपनीयता", "5. Privacy")}</h2>
<p>{bi("आपके डेटा की पूरी जानकारी यहाँ है: ", "Full details about your data: ")}<a href="../privacy/">{bi("गोपनीयता सूचना पढ़ें", "Read the privacy notice")}</a></p></section>'''

all_items = ""
for iso, thi, ten, url in ALL_POSTS:
    all_items += f'<li><h3><a href="{url}" rel="noopener">{bi(thi, ten)}</a></h3><p>{bi("तारीख: " + date_hi(iso), "Date: " + date_en(iso))}</p></li>\n'

articles = h1("सभी लेख", "All articles") + f'''
<p>{bi("ब्लॉग पर प्रकाशित सभी लेख, नए पहले। कुल " + str(len(ALL_POSTS)) + " लेख। हर लेख का लिंक ब्लॉग पर खुलता है।", "All articles published on the blog, newest first. " + str(len(ALL_POSTS)) + " articles in all. Each link opens on the blog.")}</p>
<ul>
{all_items}</ul>
<p><a href="../topics/">{bi("विषय के अनुसार देखें", "Browse by topic")}</a></p>
<p><a href="../checklist/">{bi("क्या यह असली है? 10 सवाल", "Is this real? 10 questions")}</a> &middot; <a href="../scam-steps/">{bi("ठगी हो जाए तो 6 कदम", "6 steps if you are scammed")}</a></p>
<p>{ext(BLOG, "ब्लॉग होम पेज", "Blog home page")}</p>'''

# ---------------------------------------------------------------- start
start = h1("कहाँ से शुरू करें", "Where to start") + f'''
<p>{bi("इस साइट पर नए हैं? तीन कदम में शुरुआत करें। हर कदम के साथ आगे का पन्ना जुड़ा है।", "New to this site? Start in three steps. Each step links to the next page.")}</p>
<section aria-labelledby="s-1"><h2 id="s-1">{bi("कदम 1: फ़ोन में TalkBack चालू करें", "Step 1: Turn on TalkBack on your phone")}</h2>
<p>{bi("Settings में Accessibility खोलें, फिर TalkBack चुनें और उसे चालू करें (कुछ फ़ोनों में बटन का नाम Use TalkBack होता है)। अब स्क्रीन पर जो भी है, फ़ोन बोलकर बताएगा। कुछ फ़ोनों में यह नाम थोड़ा अलग हो सकता है।", "Open Settings, then Accessibility, choose TalkBack and turn it on (the button is called Use TalkBack on some phones). From now on the phone speaks what is on the screen. On some phones the name may differ slightly.")}</p>
<p><a href="../basics/#talkback">{bi("TalkBack के 10 ज़रूरी gesture देखें", "See 10 essential TalkBack gestures")}</a></p></section>
<section aria-labelledby="s-2"><h2 id="s-2">{bi("कदम 2: पहले पाँच काम सीखें", "Step 2: Learn your first five tasks")}</h2><ul>
<li>{bi("कॉल करना और उठाना।", "Making and answering calls.")}</li>
<li>{bi("मैसेज पढ़ना और भेजना।", "Reading and sending messages.")}</li>
<li>{bi("ऐप खोलना और बंद करना।", "Opening and closing apps.")}</li>
<li>{bi("बैंक का बैलेंस देखना।", "Checking your bank balance.")}</li>
<li>{bi("शिकायत या ईमेल भेजना।", "Sending a complaint or an email.")}</li></ul>
<p>{bi("पढ़ाई में मदद चाहिए तो जुड़ें पन्ने पर सहायक (Helper) के रूप में लिखें।", "If you want help with studies, write on the Join page as a Helper.")} <a href="../join/">{bi("जुड़ें पन्ना", "Join page")}</a></p></section>
<section aria-labelledby="s-3"><h2 id="s-3">{bi("कदम 3: साइट के पाँच काम के पन्ने", "Step 3: Five useful pages on this site")}</h2><ul>
<li><a href="../basics/">{bi("NVDA और TalkBack की शुरुआत", "NVDA and TalkBack basics")}</a> — {bi("10 कीस्ट्रोक और 10 gesture, सरल भाषा में।", "10 keystrokes and 10 gestures in plain words.")}</li>
<li><a href="../pdf/">{bi("PDF पढ़ने लायक कैसे बनाएँ", "How to make a PDF readable")}</a> — {bi("सरकारी PDF स्क्रीन रीडर पर खाली बोलते हैं; चार तरीके।", "Government PDFs read as blank on a screen reader; four ways around it.")}</li>
<li><a href="../checklist/">{bi("क्या यह असली है? 10 सवाल", "Is this real? 10 questions")}</a> — {bi("पैसे भेजने या ऐप इंस्टॉल करने से पहले पूछें।", "Ask these before sending money or installing an app.")}</li>
<li><a href="../scam-steps/">{bi("ठगी हो जाए तो 6 कदम", "6 steps if you are scammed")}</a> — {bi("बैंक, 1930 और cybercrime.gov.in पर शिकायत।", "Bank, 1930 and a complaint on cybercrime.gov.in.")}</li>
<li><a href="../study/">{bi("पढ़ाई की सामग्री", "Study material")}</a> — {bi("स्क्रीन रीडर, किताबें, वीडियो और साइबर सुरक्षा कोर्स।", "Screen readers, books, videos and a cyber safety course.")}</li></ul>
<p>{bi("साइबर सुरक्षा के लेख एक जगह:", "Cyber safety articles in one place:")} <a href="../articles/">{bi("सभी लेख", "All articles")}</a></p>
<p>{bi("आगे आने वाले पन्ने: सवाल-जवाब, अभ्यास क्विज़, काम के ऐप्स की सूची और शब्दावली।", "Coming later: FAQ, practice quizzes, a list of useful apps and a glossary.")}</p></section>
<section aria-labelledby="s-4"><h2 id="s-4">{bi("रोज़ 10 मिनट", "10 minutes a day")}</h2>
<p>{bi("रोज़ 10 मिनट अभ्यास करें। हफ्ते भर में ये पाँच काम अपने आप होने लगेंगे।", "Practise 10 minutes a day. Within a week these five tasks start to feel natural.")}</p></section>'''

# ---------------------------------------------------------------- basics
NVDA_LINES = [
    ("<strong>Insert + N</strong>", "NVDA मेन्यू खोलें (Settings, Tools, Help)।", "Open the NVDA menu (Settings, Tools, Help)."),
    ("<strong>Insert + 1</strong>", "इनपुट हेल्प चालू करें; अब कोई भी key दबाएँ तो NVDA बताता है कि वह क्या करती है।", "Turn on input help; now press any key and NVDA tells you what it does."),
    ("<strong>Insert + Space</strong>", "ब्राउज़ मोड और फ़ोकस मोड के बीच बदलें; फ़ॉर्म भरने या टाइप करने के लिए फ़ोकस मोड।", "Switch between browse mode and focus mode; use focus mode to fill forms or type."),
    ("<strong>H</strong>", "अगला हेडिंग; Shift + H से पिछला। 1 से 6 दबाने पर उस लेवल का हेडिंग।", "Next heading; Shift + H goes back. Press 1 to 6 for a heading of that level."),
    ("<strong>K</strong>", "अगला लिंक; Shift + K से पिछला लिंक।", "Next link; Shift + K goes to the previous link."),
    ("<strong>T</strong>", "अगली टेबल; Shift + T से पिछली टेबल।", "Next table; Shift + T goes to the previous table."),
    ("<strong>D</strong>", "अगला लैंडमार्क (main, navigation जैसे हिस्से); Shift + D से पिछला।", "Next landmark (parts like main or navigation); Shift + D goes back."),
    ("<strong>Insert + T</strong>", "मौजूदा विंडो का टाइटल सुनें।", "Hear the title of the current window."),
    ("<strong>Insert + F7</strong>", "एलिमेंट्स लिस्ट: पेज के सारे लिंक, हेडिंग और फ़ॉर्म फ़ील्ड एक सूची में।", "Elements list: all links, headings and form fields on the page in one list."),
]
nvda_items = ''.join(f'<li>{k} — {bi(h, e)}</li>\n' for k, h, e in NVDA_LINES)
nvda_items += f'<li><strong>Insert + Down Arrow</strong> ({bi("लैपटॉप लेआउट में Insert + A", "Insert + A in laptop layout")}) — {bi("यहाँ से आगे का पूरा टेक्स्ट लगातार पढ़ें।", "Read everything from here onwards.")}</li>\n'

TB_LINES = [
    ("दाईं ओर एक उँगली से swipe करें — अगले item पर जाएँ; बाईं ओर swipe — पिछले item पर।", "Swipe right with one finger for the next item; swipe left for the previous item."),
    ("स्क्रीन पर उँगली रखकर घुमाएँ (explore by touch): जिस चीज़ पर उँगली है, TalkBack उसे पढ़ता है।", "Drag a finger around the screen (explore by touch): TalkBack reads whatever is under your finger."),
    ("double tap करें — item खोलें या चुनें; double tap and hold — दबाकर रखें (long press)।", "Double tap to open or select; double tap and hold for a long press."),
    ("दो उँगलियों से ऊपर या नीचे swipe — स्क्रीन ऊपर-नीचे स्क्रॉल; बाएँ या दाएँ swipe — बाएँ-दाएँ स्क्रॉल।", "Swipe with two fingers up or down to scroll up and down; left or right to scroll sideways."),
    ("दो उँगलियों से tap — पढ़ना रोकें या फिर शुरू करें।", "Two-finger tap to pause or resume speech."),
    ("नीचे फिर दाएँ swipe करें, या तीन उँगलियों से tap करें — TalkBack मेन्यू खुलेगा।", "Swipe down then right, or tap with three fingers, to open the TalkBack menu."),
    ("ऊपर फिर बाएँ swipe — Home स्क्रीन पर जाएँ।", "Swipe up then left to go to the Home screen."),
    ("नीचे फिर बाएँ swipe — Back जाएँ।", "Swipe down then left to go Back."),
    ("बाएँ फिर ऊपर swipe — हाल की apps (Recents) देखें।", "Swipe left then up for recent apps."),
    ("दाएँ फिर नीचे swipe — notifications देखें।", "Swipe right then down to see notifications."),
]
tb_items = ''.join(f'<li>{bi(h, e)}</li>\n' for h, e in TB_LINES)

TB_EXTRA = [
    ("दो उँगलियों से दो बार tap — कॉल उठाना या काटना, और media चालू या बंद करना।", "Two-finger double tap to answer or end a call, and to start or stop media."),
    ("चार उँगलियों से tap — Practice gestures (gesture का अभ्यास)।", "Four-finger tap to practise gestures."),
    ("तीन उँगलियों से दो बार tap — चुने हुए item का टेक्स्ट कॉपी करें।", "Three-finger double tap to copy the text of the focused item."),
]
tb_extra = ''.join(f'<li>{bi(h, e)}</li>\n' for h, e in TB_EXTRA)

basics = h1("NVDA और TalkBack की शुरुआत", "NVDA and TalkBack basics") + f'''
<p>{bi("स्क्रीन रीडर की शुरुआत के लिए दो सूचियाँ: कंप्यूटर पर NVDA और फ़ोन पर TalkBack। हर शॉर्टकट या gesture के सामने एक लाइन में उसका काम लिखा है।", "Two lists to get started with a screen reader: NVDA on a computer and TalkBack on a phone. Each shortcut or gesture has its job written beside it in one line.")}</p>
<section aria-labelledby="b-nvda"><h2 id="b-nvda">{bi("NVDA (कंप्यूटर, Windows)", "NVDA (computer, Windows)")}</h2>
<p>{bi("NVDA Windows के लिए मुफ़्त स्क्रीन रीडर है। नीचे NVDA के डिफ़ॉल्ट कीस्ट्रोक हैं; NVDA की के रूप में Insert या Caps Lock दोनों चलते हैं, यहाँ Insert लिखा है। बदलना हो तो NVDA Settings में Input Gestures खोलें।", "NVDA is a free screen reader for Windows. Below are NVDA's default keystrokes; either Insert or Caps Lock works as the NVDA key, and Insert is written here. To change them, open Input Gestures in NVDA Settings.")}</p>
<ul>
{nvda_items}</ul>
<p>{ext("https://www.nvaccess.org/download/", "NVDA डाउनलोड करें (nvaccess.org)", "Download NVDA (nvaccess.org)")}</p></section>
<section aria-labelledby="talkback"><h2 id="talkback">{bi("TalkBack (Android फ़ोन)", "TalkBack (Android phone)")}</h2>
<p>{bi("TalkBack Android फ़ोन का स्क्रीन रीडर है। चालू करने के लिए Settings में Accessibility, फिर TalkBack खोलें और उसे On करें (कुछ फ़ोनों में नाम थोड़ा अलग हो सकता है)।", "TalkBack is the screen reader on Android phones. To turn it on, open Settings, then Accessibility, then TalkBack and switch it on (the name may differ slightly on some phones).")}</p>
<ul>
{tb_items}</ul>
<h3>{bi("तीन और काम के gesture", "Three more useful gestures")}</h3><ul>
{tb_extra}</ul>
<p>{bi("कुछ फ़ोनों पर दो या ज़्यादा उँगलियों वाले gesture नहीं चलते। जाँचने के लिए TalkBack चालू रखकर तीन उँगलियों से tap करें: TalkBack मेन्यू खुले तो ये gesture चलते हैं; न खुले तो मेन्यू के लिए नीचे फिर दाएँ swipe करें।", "On some phones multi-finger gestures do not work. To check, with TalkBack on, tap with three fingers: if the TalkBack menu opens, multi-finger gestures work; if not, open the menu by swiping down then right.")}</p>
<p>{ext("https://support.google.com/accessibility/android", "Google की TalkBack मदद (आधिकारिक)", "Official Google TalkBack help")}</p></section>
<section aria-labelledby="b-next"><h2 id="b-next">{bi("अगला कदम", "Next step")}</h2>
<p>{bi("रोज़ 10 मिनट अभ्यास करें। हर नया शॉर्टकट एक हफ्ते इस्तेमाल करें, फिर अगला सीखें।", "Practise 10 minutes a day. Use each new shortcut for a week, then learn the next.")}</p>
<ul>
<li><a href="../start/">{bi("कहाँ से शुरू करें", "Where to start")}</a></li>
<li><a href="../pdf/">{bi("PDF पढ़ने लायक कैसे बनाएँ", "How to make a PDF readable")}</a></li>
<li><a href="../study/">{bi("पढ़ाई की सामग्री", "Study material")}</a></li></ul></section>'''

# ---------------------------------------------------------------- pdf
pdf = h1("PDF पढ़ने लायक कैसे बनाएँ", "How to make a PDF readable") + f'''
<p>{bi("सरकारी साइटें, स्कूल और दफ़्तर ज़्यादातर PDF देते हैं। कई PDF स्कैन किए हुए पन्नों की फ़ोटो होती हैं, जिन्हें स्क्रीन रीडर खाली बोलता है। नीचे चार तरीके हैं, आसान से शुरू करके।", "Government sites, schools and offices mostly share PDFs. Many PDFs are photos of scanned pages, which a screen reader reads as blank. Below are four ways, starting with the easiest.")}</p>
<section aria-labelledby="p-1"><h2 id="p-1">{bi("1. एक्सेसिबल कॉपी माँगें", "1. Ask for an accessible copy")}</h2>
<p>{bi("पहले उसी दफ़्तर या विभाग को ईमेल करके टेक्स्ट वाली कॉपी माँगें। ऐसा लिख सकते हैं:", "First email the same office or department and ask for a text copy. You can write:")}</p>
<blockquote><p>{bi("मैं दृष्टिबाधित हूँ और स्क्रीन रीडर इस्तेमाल करता हूँ। कृपया इस दस्तावेज़ का टेक्स्ट या सुलभ (accessible) संस्करण भेजें।", "I am blind and use a screen reader. Please send the text or an accessible version of this document.")}</p></blockquote>
<p>{bi("यह सबसे भरोसेमंद तरीका है, पर हर दफ़्तर जवाब नहीं देता। जवाब न आए तो आगे के तरीके आज़माएँ।", "This is the most reliable way, but not every office replies. If there is no reply, try the next ways.")}</p></section>
<section aria-labelledby="p-2"><h2 id="p-2">{bi("2. Google Drive से Google Docs में खोलें", "2. Open it in Google Docs from Google Drive")}</h2>
<ol>
<li>{bi("PDF को Google Drive (drive.google.com) में अपलोड करें।", "Upload the PDF to Google Drive (drive.google.com).")}</li>
<li>{bi("फ़ाइल पर राइट क्लिक करें, फिर Open with चुनें और Google Docs पर Enter दबाएँ।", "Right-click the file, choose Open with, then press Enter on Google Docs.")}</li>
<li>{bi("Drive टेक्स्ट निकालकर नया Google Doc बनाता है। अब NVDA से पढ़ें, कॉपी करें या डाउनलोड करें। टेबल, कॉलम और फ़ुटनोट ठीक से नहीं आते, इसलिए नतीजा जाँच लें।", "Drive pulls out the text into a new Google Doc. Now read it with NVDA, copy it or download it. Tables, columns and footnotes are often not detected, so check the result.")}</li></ol>
<p>{bi("Google की मदद के मुताबिक़ यह काम कंप्यूटर पर drive.google.com पर होता है, फ़ोन के Drive ऐप में नहीं। फ़ाइल PDF, JPEG, PNG या GIF हो और 2 MB से छोटी हो; टेक्स्ट कम से कम 10 पिक्सल ऊँचा हो।", "According to Google's help, this works on drive.google.com on a computer, not in the Drive app on a phone. The file should be a PDF, JPEG, PNG or GIF up to 2 MB, with text at least 10 pixels high.")}</p>
<p>{ext("https://support.google.com/drive/answer/176692", "Google Drive मदद: PDF और फ़ोटो को टेक्स्ट में बदलें", "Google Drive help: Convert PDF and photo files to text")}</p></section>
<section aria-labelledby="p-3"><h2 id="p-3">{bi("3. स्कैन किए पन्नों के लिए OCR", "3. OCR for scanned pages")}</h2>
<p>{bi("OCR का मतलब है फ़ोटो या स्कैन से अक्षर पहचानकर टेक्स्ट निकालना।", "OCR means reading letters out of a photo or scan and turning them into text.")}</p>
<ul>
<li><strong>NVDA ऐड-ऑन:</strong> {bi("NVDA Add-on Store में OCR वाले ऐड-ऑन हैं, जैसे TesseractOCR। ऐड-ऑन समुदाय बनाता है और NV Access उन्हें जाँचता नहीं, इसलिए इंस्टॉल से पहले नाम और प्रकाशक देखें।", "The NVDA Add-on Store has OCR add-ons such as TesseractOCR. Add-ons are made by the community and are not vetted by NV Access, so check the name and publisher before installing.")} {ext("https://www.nvaccess.org/addonStore/", "NVDA Add-on Store", "NVDA Add-on Store")}</li>
<li><strong>Windows 11 Snipping Tool:</strong> {bi("Win + Shift + S से स्क्रीनशॉट लें, फिर Snipping Tool में Text actions (टेक्स्ट एक्शन) से टेक्स्ट कॉपी करें।", "Take a screenshot with Win + Shift + S, then use Text actions in Snipping Tool to copy the text.")}</li>
<li><strong>Microsoft PowerToys का Text Extractor (मुफ़्त):</strong> {bi("Win + Shift + T दबाकर टेक्स्ट के ऊपर box खींचें; टेक्स्ट clipboard में आ जाता है। इसके लिए Windows में उस भाषा की OCR भाषा-पैक होनी चाहिए।", "Press Win + Shift + T and drag a box over the text; the text lands on the clipboard. Windows needs the OCR language pack for that language.")} {ext("https://learn.microsoft.com/en-us/windows/powertoys/text-extractor", "Microsoft की Text Extractor मदद", "Microsoft's Text Extractor help")}</li></ul></section>
<section aria-labelledby="p-4"><h2 id="p-4">{bi("4. फ़ोन पर", "4. On a phone")}</h2>
<p>{bi("फ़ोन पर फ़ोटो या स्क्रीनशॉट का टेक्स्ट Google Lens से कॉपी करें: Google ऐप खोलें, Lens चुनें, फ़ोटो या स्क्रीनशॉट चुनें, टेक्स्ट पर टैप करें, फिर Select text और Copy चुनें।", "On a phone, copy text from a photo or screenshot with Google Lens: open the Google app, choose Lens, pick the photo or screenshot, tap the text, then choose Select text and Copy.")}</p>
<p>{bi("Google Drive ऐप से PDF को सीधे टेक्स्ट में बदलने का तरीका Google की मदद में नहीं लिखा है; वे कंप्यूटर पर drive.google.com पर भेजते हैं।", "Google's help does not list a way to turn a PDF into text inside the Drive app; it sends you to drive.google.com on a computer.")}</p></section>
<section aria-labelledby="p-5"><h2 id="p-5">{bi("कुछ काम न करे तो", "If nothing works")}</h2>
<p>{bi("कोई दस्तावेज़ पढ़ने लायक न बन पाए तो हमें बताएँ। हम देखेंगे कि उसका टेक्स्ट कैसे निकाला जा सकता है।", "If a document cannot be made readable, tell us. We will see how its text can be pulled out.")} <a href="../feedback/">{bi("सुझाव पन्ना", "Feedback page")}</a></p>
<ul>
<li><a href="../basics/">{bi("NVDA और TalkBack की शुरुआत", "NVDA and TalkBack basics")}</a></li>
<li><a href="../study/">{bi("पढ़ाई की सामग्री", "Study material")}</a></li></ul></section>'''

# ---------------------------------------------------------------- scam-steps
scamsteps = h1("ठगी हो जाए तो 6 कदम", "6 steps if you have been scammed") + f'''
<p>{bi("घबराएँ नहीं। नीचे दिए क्रम से करें। जल्दी शिकायत से बैंक और पुलिस के लिए पैसे रोकना आसान होता है।", "Do not panic. Follow these steps in order. A quick complaint makes it easier for the bank and the police to stop the money.")}</p>
<ol>
<li><strong>{bi("तुरंत बैंक को कॉल करें और कार्ड या UPI बंद करवाएँ।", "Call your bank at once and get the card or UPI blocked.")}</strong> {bi("बैंक के ऐप में card block या freeze और UPI बंद करने का विकल्प होता है; बैंक के customer care पर भी कह सकते हैं।", "The bank app usually has options to block or freeze the card and to stop UPI; you can also tell the bank's customer care.")}</li>
<li><strong>{bi("1930 पर कॉल करें।", "Call 1930.")}</strong> {bi("यह राष्ट्रीय साइबर हेल्पलाइन है और चौबीसों घंटे चलती है। साफ़-साफ़ बताएँ: कब हुआ, कितने पैसे गए, किस खाते, UPI, कार्ड या नंबर से, और transaction ID क्या है। कॉल पर मिला acknowledgement number SMS में आता है, उसे संभालकर रखें।", "This is the National Cyber Crime Helpline and it runs 24 hours. Say clearly: when it happened, how much money went, from which account, UPI, card or number, and the transaction ID. The acknowledgement number given on the call comes by SMS; keep it safe.")}</li>
<li><strong>{bi("cybercrime.gov.in पर शिकायत पूरी करें।", "Complete the complaint on cybercrime.gov.in.")}</strong> {bi("24 घंटे के अंदर पोर्टल खोलें, Register a Complaint चुनें, और आगे ऑनलाइन वित्तीय ठगी (online financial fraud) से जुड़ी श्रेणी चुनें। SMS में मिले acknowledgement number से पहचान करें। मोबाइल पर आया OTP सिर्फ़ पोर्टल के पन्ने पर डालें, किसी कॉल पर नहीं।", "Within 24 hours open the portal, choose Register a Complaint, then pick the category for online financial fraud. Identify yourself with the acknowledgement number from the SMS. Enter the OTP sent to your mobile only on the portal page, never on a call.")}</li>
<li><strong>{bi("शिकायत का नंबर और सबूत सहेजें।", "Save the complaint number and the evidence.")}</strong> {bi("शिकायत नंबर, transaction ID, UTR, SMS और स्क्रीनशॉट की कॉपी एक जगह रखें।", "Keep the complaint number, transaction ID, UTR, SMS and screenshots in one place.")}</li>
<li><strong>{bi("बैंक को लिखित शिकायत भेजें।", "Send a written complaint to the bank.")}</strong> {bi("ईमेल में लिखें: कब और कितने पैसे गए, किस transaction ID से, और 1930 तथा पोर्टल पर शिकायत का नंबर। जवाब न आए तो फिर लिखें और शाखा में भी बताएँ।", "In the email write: when and how much money went, the transaction ID, and the numbers from the 1930 and portal complaints. If there is no reply, write again and also tell the branch.")}</li>
<li><strong>{bi("धोखे वाला नंबर, ऐप या मैसेज हमें भेजें।", "Send us the fraudster's number, app or message.")}</strong> {bi("ताकि हम दूसरों को आगाह कर सकें और लेखों में जोड़ सकें।", "So that we can warn others and add it to our articles.")} <a href="../concern/">{bi("शिकायत पन्ना", "Concern page")}</a></li>
</ol>
<section aria-labelledby="sc-form"><h2 id="sc-form">{bi("ऑनलाइन फ़ॉर्म में क्या लिखें", "What to write in the online form")}</h2><ul>
<li>{bi("कब हुआ (तारीख और समय), कितने पैसे गए, किस ऐप, नंबर या खाते से।", "When it happened (date and time), how much money went, and from which app, number or account.")}</li>
<li>{bi("Transaction ID या UTR, और जिस नंबर या खाते में पैसे गए हों।", "The transaction ID or UTR, and the number or account the money went to.")}</li>
<li>{bi("फ़ॉर्म के हर खाने का अपना लेबल होता है; Tab से एक-एक खाना पढ़ते जाएँ, या NVDA में Insert + F7 से फ़ील्ड की सूची खोलें।", "Every form field has its own label; read them one by one with Tab, or open the list of fields with Insert + F7 in NVDA.")}</li></ul></section>
<section aria-labelledby="sc-lim"><h2 id="sc-lim">{bi("हम क्या नहीं कर सकते", "What we cannot do")}</h2>
<p>{bi("हम पैसे वापस नहीं दिला सकते, ठगी की जाँच नहीं कर सकते और पुलिस या बैंक की जगह नहीं हैं। यह काम बैंक, 1930 हेल्पलाइन और पुलिस करते हैं।", "We cannot recover money, cannot investigate a fraud, and are not a substitute for the bank or the police. That work is done by the bank, the 1930 helpline and the police.")}</p>
<p><a href="https://cybercrime.gov.in" rel="noopener">cybercrime.gov.in</a></p></section>
<section aria-labelledby="sc-more"><h2 id="sc-more">{bi("आगे क्या पढ़ें", "What to read next")}</h2><ul>
<li><a href="../checklist/">{bi("क्या यह असली है? 10 सवाल", "Is this real? 10 questions")}</a></li>
<li><a href="../rights/">{bi("अधिकार और शिकायत के लिंक", "Rights and complaint links")}</a></li>
<li><a href="../concern/">{bi("शिकायत दर्ज करें", "Raise a concern")}</a></li></ul></section>'''

# ---------------------------------------------------------------- checklist
checklist = h1("क्या यह असली है? 10 सवाल", "Is this real? 10 questions") + f'''
<p>{bi("पैसे भेजने, ऐप इंस्टॉल करने या KYC करने से पहले ये 10 सवाल पूछें। एक भी जवाब में शक हो तो रुक जाएँ।", "Ask these 10 questions before sending money, installing an app or doing KYC. If even one answer is doubtful, stop.")}</p>
<ol>
<li><strong>{bi("कंपनी का पूरा नाम और पता क्या है?", "What is the company's full name and address?")}</strong></li>
<li><strong>{bi("वेबसाइट का पता सरकारी है या जाना-माना?", "Is the website address official or well known?")}</strong> {bi("भारत सरकार की साइटों के पते के अंत में अक्सर .gov.in या .nic.in होता है।", "Government of India sites usually end in .gov.in or .nic.in.")}</li>
<li><strong>{bi("ऐप किसने बनाया और कितने लोगों ने डाउनलोड किया?", "Who made the app and how many people have downloaded it?")}</strong></li>
<li><strong>{bi("क्या वह ऐप SMS, contacts और screen पढ़ने की permission माँगता है?", "Does the app ask for permission to read SMS, contacts and the screen?")}</strong> {bi("काम के लिए ज़रूरी न होने वाली permission बंद रखें।", "Keep permissions that the job does not need switched off.")}</li>
<li><strong>{bi("क्या मुनाफ़े की गारंटी दी जा रही है?", "Is a guaranteed return being promised?")}</strong> {bi("पक्के मुनाफ़े का वादा खतरे की निशानी है।", "A promise of guaranteed profit is a warning sign.")}</li>
<li><strong>{bi("क्या लिंक WhatsApp या Telegram से आया है?", "Did the link come on WhatsApp or Telegram?")}</strong></li>
<li><strong>{bi("क्या पैसे सिर्फ़ UPI या किसी व्यक्ति के खाते में माँगे जा रहे हैं?", "Is the money being asked only by UPI or into a person's account?")}</strong></li>
<li><strong>{bi("क्या वही जानकारी कंपनी की आधिकारिक साइट पर भी लिखी है?", "Is the same information on the company's official website too?")}</strong></li>
<li><strong>{bi("क्या तुरंत करने का दबाव डाला जा रहा है?", "Is there pressure to do it immediately?")}</strong> {bi("जल्दी करने का दबाव ठगी का आम तरीका है।", "Pressure to hurry is a common trick in scams.")}</li>
<li><strong>{bi("क्या घर के किसी समझदार व्यक्ति को दिखाया?", "Have you shown it to a sensible person at home?")}</strong></li>
</ol>
<section aria-labelledby="ch-more"><h2 id="ch-more">{bi("एक भी जवाब में शक हो तो", "If even one answer is doubtful")}</h2>
<p>{bi("पैसे न भेजें और ऐप इंस्टॉल न करें। पहले बैंक को बताएँ या हमें लिखें। ठगी हो जाए तो 6 कदम वाले पन्ने पर जाएँ।", "Do not send money and do not install the app. First tell your bank or write to us. If money has already gone, go to the 6 steps page.")}</p>
<ul>
<li><a href="../scam-steps/">{bi("ठगी हो जाए तो 6 कदम", "6 steps if you are scammed")}</a></li>
<li><a href="../concern/">{bi("शिकायत दर्ज करें", "Raise a concern")}</a></li>
<li><a href="../articles/">{bi("साइबर सुरक्षा के सारे लेख", "All cyber safety articles")}</a></li></ul></section>'''


TITLES = {
    "start": ("कहाँ से शुरू करें", "Where to start"),
    "basics": ("NVDA और TalkBack की शुरुआत", "NVDA and TalkBack basics"),
    "pdf": ("PDF पढ़ने लायक कैसे बनाएँ", "How to make a PDF readable"),
    "scamsteps": ("ठगी हो जाए तो 6 कदम", "6 steps if you have been scammed"),
    "checklist": ("क्या यह असली है? 10 सवाल", "Is this real? 10 questions"),
}

bodies = {
    "privacy": privacy, "home": home, "about": about, "topics": topics, "articles": articles,
    "access": access, "contact": contact, "feedback": feedback,
    "join": join, "concern": concern, "news": news, "reports": reports,
    "rights": rights, "study": study, "terms": terms,
    "start": start, "basics": basics, "pdf": pdf, "scamsteps": scamsteps, "checklist": checklist,
}

for p, k, h, e in pages:
    root = "../" if p else ""
    os.makedirs(p or ".", exist_ok=True)
    th, te = TITLES.get(k, (h, e))
    open((p or "") + "index.html", "w", encoding="utf-8").write(page(k, root, th, te, bodies[k]))

open("404.html", "w", encoding="utf-8").write(page("", "/", "पेज नहीं मिला", "Page not found",
    h1("पेज नहीं मिला", "Page not found") + f'<p>{bi("जो पन्ना आप खोलना चाहते थे वह यहाँ नहीं है।", "The page you wanted is not here.")}</p><p>{bi("जो पेज चाहिए था, उसका लिंक यहाँ से लें: ", "For the page you wanted, use these links: ")}<a href="/">{bi("होम", "Home")}</a>, <a href="/topics/">{bi("विषय", "Topics")}</a>, <a href="/study/">{bi("पढ़ाई", "Study")}</a></p>'))

urls = ["", "start/", "basics/", "pdf/", "checklist/", "scam-steps/", "about/", "topics/", "articles/", "accessibility/", "join/", "concern/", "news/",
        "reports/", "rights/", "study/", "contact/", "feedback/", "privacy/", "terms/"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f'<url><loc>{ORG}{u}</loc><lastmod>2026-12-31</lastmod></url>\n'
sm += '</urlset>\n'
open("sitemap.xml", "w", encoding="utf-8").write(sm)
open("robots.txt", "w", encoding="utf-8").write("User-agent: *\nAllow: /\n\nSitemap: https://mysterious-world-internet.github.io/sitemap.xml\n")
open(".nojekyll", "w").write("")
print("done", len(pages), "pages")
