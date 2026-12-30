# -*- coding: utf-8 -*-
import sys

p = sys.argv[1] if len(sys.argv) > 1 else 'gen.py'
s = open(p, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert old in s, old[:80]
    s = s.replace(old, new, count)

# 1) home: add "See all articles" link after the latest articles section
old = '{ext(POSTS[2][3], "Ghost Tap गाइड पढ़ें", "Read the Ghost Tap guide")}</p></article>\n</section>'
new = '{ext(POSTS[2][3], "Ghost Tap गाइड पढ़ें", "Read the Ghost Tap guide")}</p></article>\n<p><a href="articles/">' + '{bi("सभी लेख देखें", "See all articles")}' + '</a></p>\n</section>'
rep(old, new)

# 2) topics block
start = s.index('# ---------------------------------------------------------------- topics')
end = s.index('# ---------------------------------------------------------------- accessibility')
topics_new = '''# ---------------------------------------------------------------- topics
more_posts = [1, 2, 11]
extra_items = ""
for i in more_posts:
    iso, thi, ten, url = POSTS[i]
    extra_items += f'<li><h3><a href="{url}" rel="noopener">{bi(thi, ten)}</a></h3><p>{bi("तारीख: " + date_hi(iso), "Date: " + date_en(iso))}</p></li>\\n'

topics = h1("विषय", "Topics") + f\'\'\'
<p>{bi("ब्लॉग पर ये विषय पहले से हैं। हर विषय के लेख ब्लॉग पर पढ़ें।", "These topics are covered on the blog. Read each full article on the blog.")}</p>
<section aria-labelledby="t1"><h2 id="t1">{bi("बैंकिंग और वित्तीय ठगी", "Banking and financial scams")}</h2><ul>
{card("OTP स्कैम", "OTP scams", "OTP कभी किसी से साझा न करें।", "Never share an OTP.", POSTS[10][3])}
{card("QR कोड स्कैम", "QR code scams", "पैसे पाने के लिए QR स्कैन करने की ज़रूरत नहीं होती।", "You never need to scan a QR code to receive money.", POSTS[8][3])}
{card("Digital Gold और निवेश ठगी", "Digital gold and investment scams", "पक्के मुनाफे का वादा करने वाले App और Group से बचें।", "Stay away from apps and groups that promise guaranteed returns.", POSTS[0][3])}</ul></section>
<section aria-labelledby="t2"><h2 id="t2">{bi("फ़िशिंग और सोशल मीडिया", "Phishing and social media")}</h2><ul>
{card("फ़िशिंग", "Phishing", "नकली लिंक और संदेशों को पहचानना।", "How to spot fake links and messages.", POSTS[12][3])}
{card("नकली AI ऐप्स", "Fake AI apps", "अनजान ऐप इंस्टॉल करने से पहले जाँचें।", "Check before you install unknown apps.", POSTS[6][3])}
{card("e-Challan ठगी", "e-Challan scams", "नकली चालान संदेश और लिंक से सावधान रहें।", "Be careful with fake challan messages and links.", POSTS[7][3])}</ul></section>
<section aria-labelledby="t3"><h2 id="t3">{bi("AI और प्राइवेसी", "AI and privacy")}</h2><ul>
{card("वॉइस क्लोनिंग", "Voice cloning", "किसी की आवाज़ में नकली कॉल से कैसे बचें।", "How to avoid fake calls in a known voice.", POSTS[9][3])}
{card("डिजिटल फुटप्रिंट", "Digital footprint", "ऑनलाइन आपकी कौन सी जानकारी दिखती है।", "What information about you is visible online.", POSTS[4][3])}
{card("स्मार्ट होम सुरक्षा", "Smart home security", "IoT डिवाइस सुरक्षित रखना।", "Keeping IoT devices safe.", POSTS[3][3])}
{card("फोटो की EXIF जानकारी", "EXIF data in photos", "फोटो में छुपी लोकेशन और निजी जानकारी।", "Hidden location and personal information in photos.", POSTS[5][3])}</ul></section>
<section aria-labelledby="t4"><h2 id="t4">{bi("और लेख", "More articles")}</h2>
<p>{bi("ये लेख ऊपर के किसी विषय में नहीं आते, इसलिए इन्हें यहाँ अलग रखा है।", "These articles do not fit the topics above, so they are listed here.")}</p><ul>
{extra_items}</ul></section>
<p><a href="../articles/">{bi("सभी लेख एक जगह देखें", "See all articles in one place")}</a></p>
<p>{ext(BLOG, "ब्लॉग पर सभी लेख पढ़ें", "Read all articles on the blog")}</p>\'\'\'

'''
s = s[:start] + topics_new + s[end:]

# 3) accessibility block: add "How to use this site" section
start = s.index('# ---------------------------------------------------------------- accessibility')
end = s.index('# ---------------------------------------------------------------- forms (third-party form service)')
access_new = '''# ---------------------------------------------------------------- accessibility
access = h1("एक्सेसिबिलिटी और NVDA ऐड-ऑन", "Accessibility and NVDA add-ons") + f\'\'\'
<p>{bi("यह हिस्सा दृष्टिबाधित उपयोगकर्ताओं के लिए है।", "This section is for blind and low vision users.")}</p>
<section aria-labelledby="a-use"><h2 id="a-use">{bi("इस साइट का इस्तेमाल कैसे करें", "How to use this site")}</h2><ul>
<li>{bi("भाषा: ऊपर \\"भाषा\\" में तीन बटन हैं: \\"दोनों Both\\", \\"हिन्दी\\" और \\"English\\"। जिस बटन पर Enter या Space दबाएँगे, पूरा पेज उसी भाषा में दिखेगा और आपकी पसंद इसी ब्राउज़र में सेव रहेगी।", "Language: at the top, under Language, there are three buttons: Both, Hindi and English. Press Enter or Space on one and the whole page shows in that choice; it stays saved in this browser.")}</li>
<li>{bi("सुनें (Listen): ऊपर \\"सुनें Listen\\" बटन दबाने पर पेज की मुख्य सामग्री ब्राउज़र की आवाज़ में पढ़ी जाती है। दोबारा दबाने पर पढ़ना रुक जाता है। आवाज़ फ़ोन या कंप्यूटर की सेटिंग पर निर्भर है; अगर आवाज़ न चले तो फ़ोन पर TalkBack या कंप्यूटर पर NVDA से पढ़ें।", "Listen: pressing the Listen button at the top reads the main content aloud in the browser's voice. Press it again to stop. The voice depends on your phone or computer settings; if no voice plays, read with TalkBack on the phone or NVDA on the computer.")}</li>
<li>{bi("डार्क मोड: \\"डार्क मोड Dark mode\\" बटन से रंग उलट जाते हैं और रोशनी कम पड़ती है। दोबारा दबाने पर सामान्य रंग लौट आते हैं।", "Dark mode: the Dark mode button switches to a dark colour scheme with less glare. Press again to return to the normal colours.")}</li>
<li>{bi("एनिमेशन बंद: \\"एनिमेशन बंद Stop animation\\" बटन से हिलने-डुलने वाली चीज़ें रुक जाती हैं।", "Stop animation: the Stop animation button stops moving elements.")}</li>
<li>{bi("अनुवाद: \\"इस पेज का अनुवाद करें\\" सूची में से कोई भाषा चुनकर \\"अनुवाद करें\\" दबाएँ; पेज Google Translate में खुलेगा।", "Translate: choose a language from the Translate this page list and press Translate; the page opens in Google Translate.")}</li>
<li>{bi("स्किप लिंक: कीबोर्ड से पहला Tab दबाने पर \\"मुख्य सामग्री पर जाएँ\\" लिंक मिलता है, जो सीधे पेज की सामग्री पर ले जाता है।", "Skip link: the first Tab on a keyboard reaches the Skip to main content link, which jumps straight to the page content.")}</li></ul>
<p>{bi("साइट की हर सेटिंग (भाषा, डार्क मोड, एनिमेशन) आपके ही ब्राउज़र में रहती है, हमारे पास नहीं जाती।", "Every setting (language, dark mode, animation) stays in your own browser and is not sent to us.")}</p></section>
<section aria-labelledby="a1"><h2 id="a1">{bi("NVDA ऐड-ऑन", "NVDA add-ons")}</h2>
<p>{bi("हमारे बनाए NVDA ऐड-ऑन यहाँ जोड़े जाएँगे। डाउनलोड लिंक जल्द।", "NVDA add-ons we make will be listed here. Download links coming soon.")}</p>
</section>
<section aria-labelledby="a2"><h2 id="a2">{bi("इस साइट की एक्सेसिबिलिटी", "Accessibility of this site")}</h2><ul>
<li>{bi("मुख्य सामग्री पर जाने का स्किप लिंक।", "Skip link to main content.")}</li>
<li>{bi("सही हेडिंग, लैंडमार्क और सूचियाँ।", "Proper headings, landmarks and lists.")}</li>
<li>{bi("हिन्दी और अंग्रेज़ी का बटन, और साथ में दोनों भाषाएँ दिखाने की सुविधा।", "Language buttons for Hindi, English or both together.")}</li>
<li>{bi("सुनें बटन: ब्राउज़र की आवाज़ से पेज पढ़ता है।", "Listen button: reads the page with the browser voice.")}</li>
<li>{bi("डार्क मोड और एनिमेशन बंद करने का विकल्प।", "Dark mode and a stop-animation option.")}</li>
<li>{bi("फ़ॉर्म के हर खाने पर लेबल।", "Every form field has a label.")}</li></ul>
<p>{bi("कोई समस्या मिले तो सुझाव पेज पर बताएँ।", "If you find a problem, tell us on the feedback page.")}</p></section>\'\'\'

'''
s = s[:start] + access_new + s[end:]

# 4) contact block: add YouTube / WhatsApp section
start = s.index('contact = h1(')
end = s.index('feedback = h1(')
contact_new = '''contact = h1("संपर्क", "Contact") + f\'\'\'
<p>{bi("हमसे संपर्क करने के लिए नीचे दिया फ़ॉर्म भरें, या सीधे ईमेल करें।", "To contact us, fill in the form below, or email us directly.")}</p>
<p>{bi("ईमेल:", "Email:")} <a href="mailto:{MAIL}">{MAIL}</a></p>
<section aria-labelledby="c-follow"><h2 id="c-follow">{bi("YouTube और WhatsApp", "YouTube and WhatsApp")}</h2><ul>
<li>{ext(YT, "YouTube चैनल", "YouTube channel")}</li>
<li><a href="https://wa.me/917011568543" rel="noopener">{bi("WhatsApp: +91 70115 68543", "WhatsApp: +91 70115 68543")}</a></li>
<li>{ext(BLOG, "ब्लॉग", "Blog")}</li></ul>
<p>{bi("WhatsApp नंबर पर संदेश भेज सकते हैं। OTP, पासवर्ड या पैसे कभी न भेजें; हम कभी नहीं माँगते।", "You can send a message on the WhatsApp number. Never send an OTP, password or money; we never ask for them.")}</p></section>
<h2>{bi("संपर्क फ़ॉर्म", "Contact form")}</h2>\'\'\' + form("CONTACT", "Contact") + f\'\'\'
<p>{bi("हम जल्द जवाब देने की कोशिश करेंगे। हम यह वादा नहीं कर सकते कि हर संदेश का जवाब मिलेगा।", "We will try to reply soon. We cannot promise a reply to every message.")}</p>
<section aria-labelledby="c-mis"><h2 id="c-mis">{bi("दुरुपयोग की सूचना", "Report misuse")}</h2>
<p>{bi("अगर कोई हमारे नाम पर ठगी करे, धमकी दे या इस साइट का गलत इस्तेमाल करे, तो ईमेल करके बताएं।", "If someone uses our name to cheat people, threatens them or misuses this site, tell us by email.")}</p>
<p><a href="mailto:{MAIL}">{MAIL}</a></p></section>\'\'\'

'''
s = s[:start] + contact_new + s[end:]

# 5) articles page + bodies
old = 'bodies = {\n    "privacy": privacy, "home": home, "about": about, "topics": topics,'
new = '''all_items = ""
for iso, thi, ten, url in ALL_POSTS:
    all_items += f'<li><h3><a href="{url}" rel="noopener">{bi(thi, ten)}</a></h3><p>{bi("तारीख: " + date_hi(iso), "Date: " + date_en(iso))}</p></li>\\n'

articles = h1("सभी लेख", "All articles") + f\'\'\'
<p>{bi("ब्लॉग पर प्रकाशित सभी लेख, नए पहले। कुल " + str(len(ALL_POSTS)) + " लेख। हर लेख का लिंक ब्लॉग पर खुलता है।", "All articles published on the blog, newest first. " + str(len(ALL_POSTS)) + " articles in all. Each link opens on the blog.")}</p>
<ul>
{all_items}</ul>
<p><a href="../topics/">{bi("विषय के अनुसार देखें", "Browse by topic")}</a></p>
<p>{ext(BLOG, "ब्लॉग होम पेज", "Blog home page")}</p>\'\'\'

bodies = {
    "privacy": privacy, "home": home, "about": about, "topics": topics, "articles": articles,'''
rep(old, new)

# 6) sitemap urls
old = '''urls = ["", "about/", "topics/", "accessibility/", "join/", "concern/", "news/",
        "reports/", "rights/", "study/", "contact/", "feedback/", "privacy/", "terms/"]'''
new = '''urls = ["", "about/", "topics/", "articles/", "accessibility/", "join/", "concern/", "news/",
        "reports/", "rights/", "study/", "contact/", "feedback/", "privacy/", "terms/"]'''
rep(old, new)
rep("<lastmod>2026-12-30</lastmod>", "<lastmod>2026-12-31</lastmod>")

open(p, 'w', encoding='utf-8').write(s)
print('patched ok', len(s))
