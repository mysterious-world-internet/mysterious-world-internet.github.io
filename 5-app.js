(function(){
var d=document,h=d.documentElement,b=d.body,st=d.getElementById('status');
function get(k){try{return localStorage.getItem(k)}catch(e){return null}}
function set(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function say(t){st.textContent='';setTimeout(function(){st.textContent=t},50)}
function lang(l,quiet){h.setAttribute('data-lang',l);h.lang=l;set('lang',l);
 if(!quiet)say(l==='hi'?'भाषा हिन्दी':'Language English')}
lang(get('lang')||'en',true);
d.getElementById('btn-lang').onclick=function(){lang(h.getAttribute('data-lang')==='hi'?'en':'hi')};
function tog(id,key,fn,onTxt,offTxt){var bt=d.getElementById(id);function ap(v){bt.setAttribute('aria-pressed',v);fn(v)}
 ap(get(key)==='1');bt.onclick=function(){var v=bt.getAttribute('aria-pressed')!=='true';set(key,v?'1':'0');ap(v);say(v?onTxt:offTxt)}}
var hi=function(){return h.getAttribute('data-lang')==='hi'};
tog('btn-dark','dark',function(v){b.classList.toggle('dark',v)},'Dark mode on','Dark mode off');
tog('btn-motion','nomotion',function(v){b.classList.toggle('nomotion',v)},'Animation off','Animation on');
var ls=d.getElementById('btn-listen'),speaking=false;
ls.onclick=function(){
 if(!('speechSynthesis' in window)){say('Listen is not supported in this browser');return}
 if(speaking){speechSynthesis.cancel();speaking=false;ls.setAttribute('aria-pressed','false');return}
 var m=d.getElementById('main'),l=h.getAttribute('data-lang'),t=[];
 m.querySelectorAll('h1,h2,h3,p,li').forEach(function(e){
  var s=e.querySelector('[data-l="'+l+'"]');var x=s?s.textContent:(e.querySelector('[data-l]')?'':e.textContent);
  if(x&&x.trim())t.push(x.trim())});
 var u=new SpeechSynthesisUtterance(t.join('. '));u.lang=l==='hi'?'hi-IN':'en-IN';
 u.onend=function(){speaking=false;ls.setAttribute('aria-pressed','false')};
 speaking=true;ls.setAttribute('aria-pressed','true');speechSynthesis.speak(u)};
var tb=d.getElementById('btn-tr');
if(tb)tb.onclick=function(){
 var u=location.href.split('#')[0];
 if(location.protocol!=='https:'&&location.protocol!=='http:'||/^(localhost|127\.)/.test(location.hostname)){say(hi()?'अनुवाद तभी काम करेगा जब साइट इंटरनेट पर प्रकाशित होगी।':'Translate works only once the site is published online.');return}
 var t=d.getElementById('tr-lang').value;
 say(hi()?'अनुवादित पेज खुल रहा है':'Opening translated page');
 location.href='https://translate.google.com/translate?sl=auto&tl='+encodeURIComponent(t)+'&u='+encodeURIComponent(u)};
var f=d.getElementById('mailform');
if(f)f.addEventListener('submit',function(e){e.preventDefault();
 var n=f.name.value.trim(),m=f.msg.value.trim(),er=d.getElementById('formerr');
 if(!n){er.textContent=hi()?'कृपया नाम लिखें।':'Please enter your name.';f.name.focus();return}
 if(!m){er.textContent=hi()?'कृपया संदेश लिखें।':'Please enter your message.';f.msg.focus();return}
 er.textContent='';
 location.href='mailto:'+f.dataset.to+'?subject='+encodeURIComponent(f.dataset.subject+' - '+n)+'&body='+encodeURIComponent(m)});
})();
