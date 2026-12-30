(function(){
var d=document,h=d.documentElement,b=d.body,st=d.getElementById('status');
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function say(t){if(!st)return;st.textContent='';setTimeout(function(){st.textContent=t},50)}
function mode(){var l=h.getAttribute('data-lang');return (l==='hi'||l==='en')?l:'both'}
function msgs(hi,en,both){var m=mode();return m==='hi'?hi:(m==='en'?en:both)}

function setLang(l,quiet){
 if(l!=='hi'&&l!=='en'&&l!=='both')l='both';
 h.setAttribute('data-lang',l);
 h.lang=(l==='en')?'en':'hi';
 set('lang',l);
 var bs=d.querySelectorAll('.langbtn'),i;
 for(i=0;i<bs.length;i++){bs[i].setAttribute('aria-pressed',bs[i].getAttribute('data-set')===l?'true':'false')}
 if(!quiet)say(l==='hi'?'भाषा: हिन्दी':(l==='en'?'Language: English':'भाषा: हिन्दी और English'));
}
setLang(get('lang')||'both',true);
var lbs=d.querySelectorAll('.langbtn');
for(var i=0;i<lbs.length;i++){(function(btn){btn.onclick=function(){setLang(btn.getAttribute('data-set'))}})(lbs[i])}

function tog(id,key,fn,onTxt,offTxt){
 var bt=d.getElementById(id);if(!bt)return;
 function ap(v){bt.setAttribute('aria-pressed',v);fn(v)}
 ap(get(key)==='1');
 bt.onclick=function(){var v=bt.getAttribute('aria-pressed')!=='true';set(key,v?'1':'0');ap(v);say(v?onTxt:offTxt)}
}
tog('btn-dark','dark',function(v){b.classList.toggle('dark',v)},'Dark mode on','Dark mode off');
tog('btn-motion','nomotion',function(v){b.classList.toggle('nomotion',v)},'Animation off','Animation on');

var ls=d.getElementById('btn-listen'),speaking=false;
if(ls)ls.onclick=function(){
 if(!('speechSynthesis' in window)){say('Listen is not supported in this browser');return}
 if(speaking){speechSynthesis.cancel();speaking=false;ls.setAttribute('aria-pressed','false');return}
 var m=d.getElementById('main'),l=mode(),t=[];
 var sel='h1,h2,h3,p,li,label,legend';
 m.querySelectorAll(sel).forEach(function(e){
  var kid=e.querySelector(sel);if(kid)return;
  var x;
  if(l==='both'){x=e.textContent}
  else{var s=e.querySelector('[data-l="'+l+'"]');x=s?s.textContent:(e.querySelector('[data-l]')?'':e.textContent)}
  x=(x||'').replace(/\s+/g,' ').trim();
  if(x)t.push(x);
 });
 if(!t.length)return;
 var u=new SpeechSynthesisUtterance(t.join('. '));
 u.lang=(l==='en')?'en-IN':'hi-IN';
 u.onend=function(){speaking=false;ls.setAttribute('aria-pressed','false')};
 speaking=true;ls.setAttribute('aria-pressed','true');speechSynthesis.speak(u);
};

var tb=d.getElementById('btn-tr');
if(tb)tb.onclick=function(){
 var u=location.href.split('#')[0];
 if(location.protocol!=='https:'&&location.protocol!=='http:'||/^(localhost|127\.)/.test(location.hostname)){
  say(msgs('अनुवाद तभी काम करेगा जब साइट इंटरनेट पर प्रकाशित होगी।','Translate works only once the site is published online.','Translate works only once the site is published online. / अनुवाद तभी काम करेगा जब साइट इंटरनेट पर प्रकाशित होगी।'));
  return;
 }
 var t=d.getElementById('tr-lang').value;
 say(msgs('अनुवादित पेज खुल रहा है','Opening translated page','Opening translated page / अनुवादित पेज खुल रहा है'));
 location.href='https://translate.google.com/translate?sl=auto&tl='+encodeURIComponent(t)+'&u='+encodeURIComponent(u);
};

function buildMail(f,to,subject){
 var els=f.elements,i,el,parts=[],v,lab;
 for(i=0;i<els.length;i++){
  el=els[i];
  if(!el.name||el.name==='agree'||el.type==='checkbox'||el.type==='submit')continue;
  v=(el.value||'').replace(/^\s+|\s+$/g,'');
  if(!v)continue;
  lab=el.getAttribute('data-label')||el.name;
  parts.push(lab+': '+v);
 }
 return 'mailto:'+to+'?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(parts.join('\n'));
}

function errText(er,hi,en){er.textContent=hi?hi:en;er.focus&&er.focus()}

var jf=d.getElementById('joinform');
if(jf)jf.addEventListener('submit',function(e){
 e.preventDefault();
 var er=d.getElementById('joinerr');
 var n=jf.elements['name'],em=jf.elements['email'],ro=jf.elements['role'],wh=jf.elements['why'],ag=jf.elements['agree'];
 var hi=(mode()!=='en');
 function fail(msgHi,msgEn,el){er.textContent=hi?msgHi:msgEn;el.focus();return}
 if(!n.value.replace(/\s/g,'')){fail('कृपया अपना नाम लिखें।','Please enter your name.',n);return}
 if(!em.value||em.value.indexOf('@')<1){fail('कृपया सही ईमेल पता लिखें।','Please enter a valid email address.',em);return}
 if(!ro.value){fail('कृपया एक भूमिका चुनें।','Please choose a role.',ro);return}
 if(!wh.value.replace(/\s/g,'')){fail('कृपया लिखें कि आप क्यों जुड़ना चाहते हैं।','Please write why you want to join.',wh);return}
 if(!ag.checked){fail('कृपया नियम और शर्तें मानने वाला बॉक्स टिक करें।','Please tick the box to accept the terms.',ag);return}
 er.textContent='';
 location.href=buildMail(jf,'shyamchoudhary496@gmail.com','Join request: '+ro.value+' - '+n.value);
 say(hi?'आपका ईमेल ऐप खुल रहा है। पत्र भेजना न भूलें।':'Your email app is opening. Do not forget to send the message.');
});

var cf=d.getElementById('concernform');
if(cf)cf.addEventListener('submit',function(e){
 e.preventDefault();
 var er=d.getElementById('concernerr');
 var n=cf.elements['name'],co=cf.elements['contact'],ty=cf.elements['type'],ms=cf.elements['message'],ag=cf.elements['agree'];
 var hi=(mode()!=='en');
 function fail(msgHi,msgEn,el){er.textContent=hi?msgHi:msgEn;el.focus();return}
 if(!n.value.replace(/\s/g,'')){fail('कृपया अपना नाम लिखें।','Please enter your name.',n);return}
 if(!co.value.replace(/\s/g,'')){fail('कृपया ईमेल या फ़ोन नंबर लिखें।','Please enter an email or phone number.',co);return}
 if(!ty.value){fail('कृपया चुनें कि शिकायत किस बारे में है।','Please choose what the concern is about.',ty);return}
 if(!ms.value.replace(/\s/g,'')){fail('कृपया अपनी बात लिखें।','Please write your message.',ms);return}
 if(!ag.checked){fail('कृपया सहमति वाला बॉक्स टिक करें।','Please tick the consent box.',ag);return}
 er.textContent='';
 location.href=buildMail(cf,'shyamchoudhary496@gmail.com','Concern: '+ty.value+' - '+n.value);
 say(hi?'आपका ईमेल ऐप खुल रहा है। पत्र भेजना न भूलें।':'Your email app is opening. Do not forget to send the message.');
});
})();
