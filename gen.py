import os
SITE="Mysterious World of Internet"
MAIL=""
L={"yt":"https://www.youtube.com/@Mysteriousworldofinternet","blog":"https://mysteriousworldofinternet.blogspot.com/","gh":"REPLACE_GITHUB_LINK","ig":"https://www.instagram.com/mysteriousworldofinternet/","ln":"https://www.linkedin.com/company/mysterious-world-of-internet/"}
import re
def en_only(h):
    h=re.sub(r'<span lang="hi" data-l="hi">.*?</span>','',h,flags=re.S)
    h=re.sub(r'<span lang="en" data-l="en">(.*?)</span>',r'\1',h,flags=re.S)
    h=re.sub(r'<button type="button" id="btn-lang".*?</button>\n?','',h,flags=re.S)
    h=h.replace('aria-label="Settings / सेटिंग"','aria-label="Settings"').replace('aria-label="Main / मुख्य"','aria-label="Main"')
    h=re.sub(r'<meta name="description" content="[^"]*">','<meta name="description" content="Simple English guides on cybersecurity, scams, privacy and accessibility.">',h)
    h=h.replace('<a href="">','<a href="./">').replace('<option value="bn">','<option value="hi">Hindi</option><option value="bn">',1)
    return h
pages=[("","home","होम","Home"),("about/","about","हमारे बारे में","About"),("topics/","topics","विषय","Topics"),("accessibility/","access","एक्सेसिबिलिटी और ऐड-ऑन","Accessibility and add-ons"),("contact/","contact","संपर्क","Contact"),("feedback/","feedback","सुझाव","Feedback"),("privacy/","privacy","गोपनीयता","Privacy")]
def bi(hi,en,tag="span"):
    return f'<{tag} lang="hi" data-l="hi">{hi}</{tag}><{tag} lang="en" data-l="en">{en}</{tag}>'
def nav(cur,root):
    o=""
    for p,k,h,e in pages:
        c=' aria-current="page"' if k==cur else ''
        o+=f'<li><a href="{root}{p}"{c}>{bi(h,e)}</a></li>'
    return o
def page(cur,root,title_hi,title_en,body):
    return f'''<!DOCTYPE html>
<html lang="en" data-lang="en">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; style-src 'self'; script-src 'self'; img-src 'self' data:; form-action 'self'; base-uri 'self'">
<title>{title_en} | {SITE}</title>
<meta name="description" content="Cybersecurity, scams, privacy aur accessibility ki saral Hindi aur English jaankari. / Simple guides on cybersecurity, scams, privacy and accessibility.">
<link rel="stylesheet" href="{root}style.css"></head>
<body>
<a class="skip" href="#main"><span lang="hi" data-l="hi">मुख्य सामग्री पर जाएँ</span><span lang="en" data-l="en">Skip to main content</span></a>
<header role="banner">
<p class="brand"><a href="{root}">{SITE}</a></p>
<div class="tools" role="group" aria-label="Settings / सेटिंग">
<button type="button" id="btn-lang" aria-label="Switch between English and Hindi / अंग्रेज़ी और हिन्दी बदलें">English / हिन्दी</button>
<button type="button" id="btn-listen" aria-pressed="false"><span lang="hi" data-l="hi">सुनें</span><span lang="en" data-l="en">Listen</span></button>
<button type="button" id="btn-dark" aria-pressed="false"><span lang="hi" data-l="hi">डार्क मोड</span><span lang="en" data-l="en">Dark mode</span></button>
<button type="button" id="btn-motion" aria-pressed="false"><span lang="hi" data-l="hi">एनिमेशन बंद</span><span lang="en" data-l="en">Stop animation</span></button>
</div>
<div class="tools" role="group" aria-labelledby="tr-h">
<label id="tr-h" for="tr-lang"><span lang="hi" data-l="hi">इस पेज का अनुवाद करें:</span><span lang="en" data-l="en">Translate this page:</span></label>
<select id="tr-lang"><option value="bn">Bengali</option><option value="gu">Gujarati</option><option value="kn">Kannada</option><option value="ml">Malayalam</option><option value="mr">Marathi</option><option value="pa">Punjabi</option><option value="ta">Tamil</option><option value="te">Telugu</option><option value="ur">Urdu</option><option value="ar">Arabic</option><option value="es">Spanish</option><option value="fr">French</option><option value="de">German</option><option value="ja">Japanese</option><option value="zh-CN">Chinese (Simplified)</option></select>
<button type="button" id="btn-tr"><span lang="hi" data-l="hi">अनुवाद करें</span><span lang="en" data-l="en">Translate</span></button>
</div>
<nav aria-label="Main / मुख्य"><ul>{nav(cur,root)}</ul></nav>
</header>
<p id="status" class="sr" role="status" aria-live="polite"></p>
<main id="main" tabindex="-1">
{body}
</main>
<footer role="contentinfo"><p>{bi("यह एक शैक्षिक प्रोजेक्ट है। यहाँ की जानकारी सामान्य मार्गदर्शन है, कानूनी या बैंकिंग सलाह नहीं।","This is an educational project. The information is general guidance, not legal or banking advice.")}</p>
<p>{bi("","Read our")} <a href="{root}privacy/">{bi("गोपनीयता नोटिस","Privacy notice")}</a>. {bi("अनुवाद बटन Google Translate खोलता है।","The Translate button opens Google Translate, which is run by Google.")}</p>
<p>&copy; 2026 Mysterious World of Internet</p></footer>
<script src="{root}app.js"></script></body></html>'''
def h1(hi,en): return f'<h1 id="top" tabindex="-1">{bi(hi,en)}</h1>'
def ext(url,hi,en): return f'<a href="{url}" rel="noopener">{bi(hi,en)}</a>'
home=h1("Mysterious World of Internet में आपका स्वागत है","Welcome to Mysterious World of Internet")+f'''
<p>{bi("यहाँ साइबर सुरक्षा, ऑनलाइन ठगी, प्राइवेसी और एक्सेसिबिलिटी की जानकारी आसान हिन्दी और अंग्रेज़ी में मिलती है। साइट स्क्रीन रीडर के साथ चलाने के लिए बनाई गई है।","Simple guides on cybersecurity, online scams, privacy and accessibility. This site is built to work well with screen readers.")}</p>
<section aria-labelledby="h-find"><h2 id="h-find">{bi("आप क्या पाएँगे","What you will find")}</h2><ul>
<li>{bi("ब्लॉग लेख: बैंकिंग ठगी, OTP और QR स्कैम, फ़िशिंग, वॉइस क्लोनिंग, स्मार्ट होम सुरक्षा।","Blog articles: banking fraud, OTP and QR scams, phishing, voice cloning, smart home security.")}</li>
<li>{bi("YouTube वीडियो।","YouTube videos.")}</li>
<li>{bi("दृष्टिबाधित उपयोगकर्ताओं के लिए एक्सेसिबल ऐप्स और NVDA ऐड-ऑन की जानकारी।","Accessible apps and NVDA add-ons for blind users.")}</li></ul></section>
<section aria-labelledby="h-latest"><h2 id="h-latest">{bi("ब्लॉग से नया","Latest from the blog")}</h2>
<article><h3>{bi("सफर में पब्लिक Wi-Fi: ईविल ट्विन नेटवर्क, नकली लॉगिन पेज और मॉडेड फाइल-शेयर APK","Public Wi-Fi on the go: Evil Twin networks, fake login pages and modded file-share APKs")}</h3>
<p>{bi("पब्लिक Wi-Fi नकली हो सकता है: मिलता-जुलता ईविल ट्विन नेटवर्क या नकली कैप्टिव पोर्टल पेज सफर के दौरान बैंक डिटेल और लॉगिन सेशन ले सकता है। गाइड में तरीके और पाँच आदतें बताई गई हैं।","Public Wi-Fi can be faked: a lookalike Evil Twin network or a fake captive-portal login page can capture bank details and login sessions while you travel. This guide explains those tricks, including modded file-share APKs, and five habits that keep your data safe.")}</p>
<p>{ext("https://mysteriousworldofinternet.blogspot.com/2026/12/public-wifi-evil-twin-fake-file-share-apk.html","Wi-Fi सुरक्षा गाइड पढ़ें","Read the Wi-Fi safety guide")}</p></article>
<article><h3>{bi("Ghost Tap और नकली KYC APK: बिना कार्ड छुए पैसे कटना","Ghost Tap and fake KYC APKs: money taken without touching your card")}</h3>
<p>{bi("NFC relay और नकली KYC APK कैसे बिना कार्ड जेब से निकाले खाता खाली कर सकते हैं, और कौन सी आदतें इसे रोकती हैं।","How NFC relay attacks and fake KYC APK files can drain a bank account without the card leaving your pocket, and the habits that stop it.")}</p>
<p>{ext("https://mysteriousworldofinternet.blogspot.com/2026/12/ghost-tap-fake-kyc-apk.html","Ghost Tap गाइड पढ़ें","Read the Ghost Tap guide")}</p></article>
</section>
<section aria-labelledby="h-links"><h2 id="h-links">{bi("हमें यहाँ फ़ॉलो करें","Follow us here")}</h2><ul>
<li>{ext(L["blog"],"ब्लॉग","Blog")}</li>
<li>{ext(L["yt"],"YouTube चैनल","YouTube channel")}</li>
<li>{ext(L["ig"],"इंस्टाग्राम प्रोफ़ाइल","Instagram profile")}</li>
<li>{ext(L["ln"],"लिंक्डइन पेज","LinkedIn page")}</li>

</ul></section>
<section aria-labelledby="h-tip"><h2 id="h-tip">{bi("आज की सुरक्षा टिप","Safety tip")}</h2>
<p>{bi("कोई भी बैंक, पुलिस या कंपनी फ़ोन पर आपसे OTP, PIN या पासवर्ड नहीं माँगती। माँगे तो कॉल काट दें।","No bank, police officer or company will ask for your OTP, PIN or password on a call. If someone does, hang up.")}</p></section>'''
about=h1("हमारे बारे में","About")+f'''
<p>{bi("Mysterious World of Internet साइबर सुरक्षा, ऑनलाइन ठगी, प्राइवेसी और एक्सेसिबिलिटी पर आसान हिन्दी और अंग्रेज़ी में जानकारी देने वाला प्रोजेक्ट है। साइट स्क्रीन रीडर के साथ अच्छी तरह चलने के लिए बनाई गई है।","Mysterious World of Internet is a project that shares plain English information on cybersecurity, online scams, privacy and accessibility. The site is built to work well with screen readers.")}</p>
<h2>{bi("हम क्यों लिखते हैं","Why we write")}</h2>
<p>{bi("ऑनलाइन ठगी से बचने की जानकारी हर किसी तक सरल भाषा में पहुँचे।","So that everyone can get scam safety information in plain language.")}</p>'''
def card(hi,en,dhi,den): return f'<li><h3>{bi(hi,en)}</h3><p>{bi(dhi,den)}</p></li>'
topics=h1("विषय","Topics")+f'''
<p>{bi("ब्लॉग पर ये विषय पहले से हैं। हर विषय के लेख ब्लॉग पर पढ़ें।","These topics are covered on the blog. Read each full article on the blog.")}</p>
<section aria-labelledby="t1"><h2 id="t1">{bi("बैंकिंग और वित्तीय ठगी","Banking and financial scams")}</h2><ul>
{card("OTP स्कैम","OTP scams","OTP कभी किसी से साझा न करें।","Never share an OTP.")}
{card("QR कोड स्कैम","QR code scams","पैसे पाने के लिए QR स्कैन करने की ज़रूरत नहीं होती।","You never need to scan a QR code to receive money.")}</ul></section>
<section aria-labelledby="t2"><h2 id="t2">{bi("फ़िशिंग और सोशल मीडिया","Phishing and social media")}</h2><ul>
{card("फ़िशिंग","Phishing","नकली लिंक और संदेशों को पहचानना।","How to spot fake links and messages.")}
{card("नकली AI ऐप्स","Fake AI apps","अनजान ऐप इंस्टॉल करने से पहले जाँचें।","Check before you install unknown apps.")}</ul></section>
<section aria-labelledby="t3"><h2 id="t3">{bi("AI और प्राइवेसी","AI and privacy")}</h2><ul>
{card("वॉइस क्लोनिंग","Voice cloning","किसी की आवाज़ में नकली कॉल से कैसे बचें।","How to avoid fake calls in a known voice.")}
{card("डिजिटल फुटप्रिंट","Digital footprint","ऑनलाइन आपकी कौन सी जानकारी दिखती है।","What information about you is visible online.")}
{card("स्मार्ट होम सुरक्षा","Smart home security","IoT डिवाइस सुरक्षित रखना।","Keeping IoT devices safe.")}</ul></section>
<p>{ext(L["blog"],"ब्लॉग पर सभी लेख पढ़ें","Read all articles on the blog")}</p>'''
access=h1("एक्सेसिबिलिटी और NVDA ऐड-ऑन","Accessibility and NVDA add-ons")+f'''
<p>{bi("यह हिस्सा दृष्टिबाधित उपयोगकर्ताओं के लिए है।","This section is for blind and low vision users.")}</p>
<section aria-labelledby="a1"><h2 id="a1">{bi("NVDA ऐड-ऑन","NVDA add-ons")}</h2>
<p>{bi("हमारे बनाए NVDA ऐड-ऑन यहाँ जोड़े जाएँगे। डाउनलोड लिंक जल्द।","NVDA add-ons we make will be listed here. Download links coming soon.")}</p>
</section>
<section aria-labelledby="a2"><h2 id="a2">{bi("इस साइट की एक्सेसिबिलिटी","Accessibility of this site")}</h2><ul>
<li>{bi("मुख्य सामग्री पर जाने का स्किप लिंक।","Skip link to main content.")}</li>
<li>{bi("सही हेडिंग, लैंडमार्क और सूचियाँ।","Proper headings, landmarks and lists.")}</li>
<li>{bi("हिन्दी और अंग्रेज़ी का बटन।","Translate option for many languages.")}</li>
<li>{bi("सुनें बटन: ब्राउज़र की आवाज़ से पेज पढ़ता है।","Listen button: reads the page with the browser voice.")}</li>
<li>{bi("डार्क मोड और एनिमेशन बंद करने का विकल्प।","Dark mode and a stop-animation option.")}</li>
<li>{bi("फ़ॉर्म के हर खाने पर लेबल।","Every form field has a label.")}</li></ul>
<p>{bi("कोई समस्या मिले तो सुझाव पेज पर बताएँ।","If you find a problem, tell us on the feedback page.")}</p></section>'''
def form(kind,subj):
    return f'''<p>{bi("","This form is run on Google Forms. Name and contact details are optional. Please read the")} <a href="../privacy/">{bi("","Privacy notice")}</a> {bi("","first. Do not share passwords, OTPs, PINs, card numbers or Aadhaar numbers.")}</p><p><a href="https://docs.google.com/forms/d/e/1FAIpQLSegP9L4feVB-0HqIbd4YM0UDZOjc7Bbb9EcU6r6gcy8vyJaRg/viewform" rel="noopener">{bi("फ़ॉर्म खोलें","Open the form")}</a></p>'''
contact=h1("संपर्क","Contact")+f'<p>{bi("हमसे संपर्क करने के लिए नीचे दिया फ़ॉर्म भरें।","To contact us, fill in the form below.")}</p><h2>{bi("संपर्क फ़ॉर्म","Contact form")}</h2>'+form("CONTACT","Contact")
feedback=h1("सुझाव","Feedback")+f'<p>{bi("लेख, साइट या एक्सेसिबिलिटी पर आपकी राय हमारे लिए ज़रूरी है।","Your thoughts on the articles, the site or its accessibility help us improve.")}</p>'+form("FEEDBACK","Feedback")

privacy=h1("","Privacy notice")+f'''
<p>{bi("","Last updated: 6 December 2026.")}</p>
<p>{bi("","This notice explains what personal data this website and its contact form collect, why, and what you can do about it. We try to follow the principles of India's Digital Personal Data Protection Act, 2023.")}</p>
<section aria-labelledby="p1"><h2 id="p1">{bi("","Who we are")}</h2>
<p>{bi("","Mysterious World of Internet is an educational project. You can reach us at")} <a href="mailto:shpython87@gmail.com">shpython87@gmail.com</a>.</p></section>
<section aria-labelledby="p2"><h2 id="p2">{bi("","What we collect")}</h2>
<ul>
<li>{bi("","Browsing this site: we do not use accounts, advertising or analytics, and we do not set cookies. The site is hosted on GitHub Pages, which may log your IP address as part of running the service.")}</li>
<li>{bi("","Settings on your device: Dark mode and Stop animation are saved in your own browser (local storage). They never leave your device.")}</li>
<li>{bi("","Contact and Feedback form (Google Forms): your name and your email or phone number are optional. We also receive the message you write and the category you choose. If you report a scam, we receive the details you choose to give about what happened. Please do not include other people's personal details, and never send passwords, OTPs, PINs, card numbers or Aadhaar numbers.")}</li>
</ul></section>
<section aria-labelledby="p3"><h2 id="p3">{bi("","Why we collect it")}</h2>
<p>{bi("","Only to read your message, reply if you asked us to, fix problems on the site, and decide on new topics. We do not use it for advertising, we do not sell it, and we do not share it with anyone else.")}</p></section>
<section aria-labelledby="p4"><h2 id="p4">{bi("","Your consent")}</h2>
<p>{bi("","The form asks you to tick a box to agree to this notice before you send it. Giving your name and contact details is your choice. You can withdraw your consent at any time by emailing us. Withdrawing does not affect anything done before, but we will stop using your data and delete your form response.")}</p></section>
<section aria-labelledby="p5"><h2 id="p5">{bi("","Who can see it")}</h2>
<p>{bi("","Form responses are stored by Google in the Google account used for this project, and only the site owner opens them. Google acts as our service provider for this. Google's own privacy policy applies to how it runs Google Forms.")}</p></section>
<section aria-labelledby="p6"><h2 id="p6">{bi("","How long we keep it")}</h2>
<p>{bi("","We keep a response only as long as we need it to reply or look into your message. There is no automatic deletion timer: responses are deleted by hand, and always when you ask.")}</p></section>
<section aria-labelledby="p7"><h2 id="p7">{bi("","Your rights")}</h2>
<p>{bi("","You can ask us for a summary of the personal data we hold about you, ask us to correct or complete it, ask us to delete it, withdraw your consent, or name someone to exercise these rights for you if you die or cannot act. Email")} <a href="mailto:shpython87@gmail.com">shpython87@gmail.com</a> {bi("","and say which form response is yours (for example the date and what you wrote). We will answer as soon as we can. If you are not satisfied, you may complain to the Data Protection Board of India once it is set up and open for complaints.")}</p></section>
<section aria-labelledby="p8"><h2 id="p8">{bi("","Children")}</h2>
<p>{bi("","The form is meant for people aged 18 or older. If you are under 18, please ask a parent or guardian to send the message for you. We do not knowingly collect data from children without a parent's consent.")}</p></section>
<section aria-labelledby="p9"><h2 id="p9">{bi("","Translate and Listen")}</h2>
<p>{bi("","The Translate button opens Google Translate with the address of the page you are on. Google then handles that request under its own privacy policy. The Listen button reads the page using your browser's own voice and sends nothing to us.")}</p></section>
<section aria-labelledby="p10"><h2 id="p10">{bi("","Reporting a scam")}</h2>
<p>{bi("","We cannot investigate or recover money. If you lost money or are in danger, report it to the official channels: call 1930 or file a report at")} <a href="https://cybercrime.gov.in" rel="noopener">cybercrime.gov.in</a>, {bi("","and tell your bank at once.")}</p></section>
<section aria-labelledby="p11"><h2 id="p11">{bi("","Changes")}</h2>
<p>{bi("","If we change this notice, the new version will be on this page with a new date.")}</p></section>
'''
bodies={"privacy":privacy,"home":home,"about":about,"topics":topics,"access":access,"contact":contact,"feedback":feedback}
meta={"home":("होम","Home"),"about":("हमारे बारे में","About"),"topics":("विषय","Topics"),"access":("एक्सेसिबिलिटी","Accessibility"),"contact":("संपर्क","Contact"),"feedback":("सुझाव","Feedback"),"privacy":("गोपनीयता","Privacy")}
for p,k,h,e in pages:
    root="../" if p else ""
    os.makedirs(p or ".",exist_ok=True)
    open((p or "")+"index.html","w",encoding="utf-8").write(en_only(page(k,root,h,e,bodies[k])))
open("404.html","w",encoding="utf-8").write(en_only(page("","/","पेज नहीं मिला","Not found",h1("पेज नहीं मिला","Page not found")+f'<p><a href="./">{bi("होम पर जाएँ","Go to home")}</a></p>')))
open(".nojekyll","w").write("")
