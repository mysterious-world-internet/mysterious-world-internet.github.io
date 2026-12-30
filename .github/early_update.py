# -*- coding: utf-8 -*-
import sys

p = sys.argv[1] if len(sys.argv) > 1 else 'gen.py'
s = open(p, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, count)

# 0) UPDATED + LAST_MOD_ISO
rep('UPDATED = "30 December 2026"', 'UPDATED = "31 December 2026"\nLAST_MOD_ISO = "2026-12-31"')

# 1) POSTS: exact blog titles from the Blogger feed (newest first) + lookup helpers
start = s.index('POSTS = [')
end = s.index(']\n\n\ndef date_hi') + 1
posts_new = '''POSTS = [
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

'''
s = s[:start] + posts_new + s[end:]

# 2) pages + meta: add articles page
rep('    ("topics/", "topics", "विषय", "Topics"),',
    '    ("topics/", "topics", "विषय", "Topics"),\n    ("articles/", "articles", "सभी लेख", "All articles"),')
rep('    "topics": ("विषय", "Topics"),',
    '    "topics": ("विषय", "Topics"),\n    "articles": ("सभी लेख", "All articles"),')

# 3) nav: add Blog link
rep('''        o += f'<li><a href="{href}"{c}>{bi(h, e)}</a></li>'
    return o''',
'''        o += f'<li><a href="{href}"{c}>{bi(h, e)}</a></li>'
    bc = ' aria-current="page"' if cur == "blog" else ''
    o += f'<li><a href="{BLOG}" rel="noopener"{bc}>{bi("ब्लॉग", "Blog")}</a></li>'
    return o''')

# 4) footer: last updated date on every page
rep('<p>&copy; 2026 Mysterious World of Internet</p></footer>',
    '<p>{bi("अंतिम अपडेट: " + date_hi(LAST_MOD_ISO), "Last updated: " + date_en(LAST_MOD_ISO))}</p>\n<p>&copy; 2026 Mysterious World of Internet</p></footer>')

# 5) card(): optional article link
old_card = "def card(hi, en, dhi, den):\n    return f'<li><h3>{bi(hi, en)}</h3><p>{bi(dhi, den)}</p></li>'"
new_card = "def card(hi, en, dhi, den, url=None):\n    if url:\n        link = f'<p><a href=\"{url}\" rel=\"noopener\">{bi(\"पूरा लेख पढ़ें\", \"Read the article\")}</a></p>'\n    else:\n        link = f'<p>{bi(\"जल्द आ रहा है\", \"Coming soon\")}</p>'\n    return f'<li><h3>{bi(hi, en)}</h3><p>{bi(dhi, den)}</p>{link}</li>'"
rep(old_card, new_card)

open(p, 'w', encoding='utf-8').write(s)
print('early patched ok', len(s))
