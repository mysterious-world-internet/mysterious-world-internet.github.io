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
  if(e.closest&&e.closest('[hidden]'))return;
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

var FS_AJAX='https://formsubmit.co/ajax/shyamchoudhary496@gmail.com';
var FS_MAIL='shyamchoudhary496@gmail.com';
var FORMS=d.querySelectorAll('form.fsform');
for(var fi=0;fi<FORMS.length;fi++){(function(f){
 var st=d.getElementById(f.id+'-status');
 var btn=f.querySelector('button[type=submit]');
 function msg(hi,en,both){return st?st.textContent=msgs(hi,en,both):null}
 function bad(text,el){
  if(st){st.className='formmsg err';st.textContent=text}
  if(el&&el.focus)el.focus();
 }
 function showErr(){
  if(!st)return;
  st.className='formmsg err';
  st.textContent=msgs('संदेश नहीं भेजा जा सका। कृपया थोड़ी देर बाद फिर कोशिश करें, या सीधे '+FS_MAIL+' पर ईमेल करें।','Message could not be sent. Please try again in a little while, or email '+FS_MAIL+' directly.','संदेश नहीं भेजा जा सका। कृपया थोड़ी देर बाद फिर कोशिश करें, या सीधे '+FS_MAIL+' पर ईमेल करें। / Message could not be sent. Please try again in a little while, or email '+FS_MAIL+' directly.');
 }
 function showOk(){
  if(!st)return;
  st.className='formmsg ok';
  st.textContent=msgs('धन्यवाद! आपका संदेश भेज दिया गया है।','Thank you! Your message has been sent.','धन्यवाद! आपका संदेश भेज दिया गया है। / Thank you! Your message has been sent.');
 }
 f.addEventListener('submit',function(e){
  if(!window.fetch||!window.FormData)return;
  e.preventDefault();
  var els=f.elements,i,el,v;
  for(i=0;i<els.length;i++){
   el=els[i];
   if(!el.name)continue;
   if(el.type==='checkbox'){if(el.required&&!el.checked){
    if(el.name==='correct')bad(msgs('कृपया \'मेरी जानकारी सही है\' वाला बॉक्स भी टिक करें।','Please also tick the \'My details are correct\' box.','कृपया \'मेरी जानकारी सही है\' वाला बॉक्स भी टिक करें। / Please also tick the \'My details are correct\' box.'),el);
    else bad(msgs('कृपया सहमति वाला बॉक्स टिक करें।','Please tick the consent box.','कृपया सहमति वाला बॉक्स टिक करें। / Please tick the consent box.'),el);
    return}}
   else if(el.required){
    v=(el.value||'').replace(/^\s+|\s+$/g,'');
    if(!v){
     if(el.name==='email')bad(msgs('कृपया सही ईमेल पता लिखें।','Please enter a valid email address.','कृपया सही ईमेल पता लिखें। / Please enter a valid email address.'),el);
     else if(el.tagName==='SELECT')bad(msgs('कृपया सूची में से एक चुनें।','Please choose one option from the list.','कृपया सूची में से एक चुनें। / Please choose one option from the list.'),el);
     else bad(msgs('कृपया सभी ज़रूरी खाने भरें।','Please fill in all required fields.','कृपया सभी ज़रूरी खाने भरें। / Please fill in all required fields.'),el);
     return;
    }
    if(el.name==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)){bad(msgs('कृपया सही ईमेल पता लिखें।','Please enter a valid email address.','कृपया सही ईमेल पता लिखें। / Please enter a valid email address.'),el);return}
   }
  }
  var data={},fd=new FormData(f);
  fd.forEach(function(val,key){data[key]=(typeof val==='string')?val.replace(/^\s+|\s+$/g,''):val});
  if(data._honey){showOk();f.reset();return}
  if(st){st.className='formmsg';st.textContent=msgs('भेज रहे हैं…','Sending…','भेज रहे हैं… / Sending…')}
  if(btn)btn.disabled=true;
  fetch(FS_AJAX,{method:'POST',headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(data)})
  .then(function(r){return r.json().catch(function(){return{}}).then(function(j){return{ok:r.ok,data:j}})})
  .then(function(res){
   if(btn)btn.disabled=false;
   if(res.ok&&res.data&&String(res.data.success)==='true'){showOk();f.reset()}
   else showErr();
  })
  .catch(function(){if(btn)btn.disabled=false;showErr()});
 });
})(FORMS[fi])}

/* home name gate */
(function(){
var gate=d.getElementById('name-gate'),content=d.getElementById('home-content');
if(!gate||!content)return;
var form=d.getElementById('name-form'),inp=d.getElementById('name-input'),btn=d.getElementById('name-next'),err=d.getElementById('name-err'),greet=d.getElementById('name-greet'),skip=d.getElementById('name-skip');
function nm(){return ((inp&&inp.value)||'').replace(/^\s+|\s+$/g,'')}
function enable(){if(btn)btn.disabled=(nm()==='')}
function clearErr(){if(err){err.className='formmsg err';err.textContent=''}}
function showContent(name){
 gate.hidden=true;content.hidden=false;
 if(name&&greet){greet.hidden=false;var n=greet.querySelectorAll('.nm'),i;for(i=0;i<n.length;i++){n[i].textContent=name}}
}
if(inp){inp.addEventListener('input',function(){clearErr();enable()})}
enable();
if(form)form.addEventListener('submit',function(e){
 e.preventDefault();
 var v=nm();
 if(!v){if(err){err.className='formmsg err';err.textContent=msgs('कृपया पहले अपना नाम लिखें।','Please enter your name first.','कृपया पहले अपना नाम लिखें। / Please enter your name first.')}if(inp)inp.focus();enable();return}
 if(v.length>40)v=v.slice(0,40);
 set('mwi_name',v);
 showContent(v);
 var h=d.getElementById('top');if(h&&h.focus)h.focus();
 say(msgs('नमस्ते '+v,'Hello '+v,'नमस्ते '+v+' / Hello '+v));
});
if(skip)skip.addEventListener('click',function(e){e.preventDefault();showContent('');var h=d.getElementById('top');if(h&&h.focus)h.focus();say(msgs('पन्ना खुल गया','Page opened','Page opened / पन्ना खुल गया'))});
var saved=get('mwi_name');
if(saved&&saved.replace(/^\s+|\s+$/g,'')){showContent(saved)}else{gate.hidden=false;content.hidden=true}
})();
})();
