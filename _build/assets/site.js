/* Aleke — общий скрипт сайтов */
(function(){
'use strict';
var AL=window.AL||{};
/* список остальных услуг: на телефоне свёрнут, на ПК всегда открыт */
var rest=document.querySelector('.svc-rest');
if(rest&&window.matchMedia){var mq=matchMedia('(max-width:600px)');var setR=function(){rest.open=!mq.matches;};setR();if(mq.addEventListener)mq.addEventListener('change',setR);}
function $(s,r){return (r||document).querySelector(s);}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));}

/* меню на телефоне */
var bg=$('.burger'),mn=$('.mnav');
if(bg&&mn){
  bg.addEventListener('click',function(){var on=mn.classList.toggle('on');bg.setAttribute('aria-expanded',on);document.body.style.overflow=on?'hidden':'';});
  mn.addEventListener('click',function(e){if(e.target.closest('a')){mn.classList.remove('on');document.body.style.overflow='';}});
}

/* назад и наверх */
var fn=$('.fnav');
if(fn){
  var tick=function(){fn.classList.toggle('on',window.scrollY>500);};
  window.addEventListener('scroll',tick,{passive:true});tick();
  $('.f-up',fn).addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
  $('.f-back',fn).addEventListener('click',function(){
    if(document.referrer&&document.referrer.indexOf(location.host)>-1&&history.length>1)history.back();
    else location.href=fn.getAttribute('data-up')||'/';
  });
}

/* конверсии: звонки, WhatsApp, заявка (Google тег подключается, когда будет ID) */
function ev(n){try{if(typeof gtag==='function'){gtag('event',n,{link_url:location.pathname});if(AL.conv)gtag('event','conversion',{send_to:AL.conv,transport_type:'beacon'});}}catch(e){}}
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href^="tel:"],a[href*="wa.me/"]');
  if(a){var tel=a.href.indexOf('tel:')===0;ev(tel?'click_call':'click_whatsapp');hit(tel?'call':'wa');}
},true);

/* отчёты: бот Aleke в Telegram и панель статистики. «Новый посетитель» засчитывается только после действия живого человека */
var T0=Date.now(),sent={},MDL='',OV='';
try{if(navigator.userAgentData&&navigator.userAgentData.getHighEntropyValues)navigator.userAgentData.getHighEntropyValues(['model','platformVersion']).then(function(v){MDL=(v&&v.model)||'';OV=(v&&v.platformVersion)||'';}).catch(function(){});}catch(e){}
function hit(t){
  try{
    if(navigator.webdriver||!/(^|\.)aleke\.kz$/.test(location.hostname)||/^\/stats\//.test(location.pathname))return;
    var st=window.sessionStorage,ls=window.localStorage;
    if(t==='pv'){if(st.getItem('_h1'))return;st.setItem('_h1','1');ls.setItem('_h1n',String((+ls.getItem('_h1n')||0)+1));}
    else{if(sent[t]&&Date.now()-sent[t]<60000)return;sent[t]=Date.now();}
    var q={},u=new URLSearchParams(location.search);
    ['gclid','gbraid','wbraid','utm_source','utm_campaign','source'].forEach(function(k){var v=u.get(k);if(v)q[k]=v.slice(0,80);});
    if(t==='pv')st.setItem('_h1q',JSON.stringify({q:q,r:document.referrer||''}));
    var first={};try{first=JSON.parse(st.getItem('_h1q')||'{}');}catch(e){}
    var data=JSON.stringify({t:t,p:location.pathname,r:first.r||document.referrer||'',q:first.q||q,n:+ls.getItem('_h1n')||1,d:t==='pv'?0:Math.round((Date.now()-T0)/1000),m:MDL.slice(0,60),ov:OV.slice(0,12),sw:screen.width,sh:screen.height,dpr:window.devicePixelRatio||1,tp:navigator.maxTouchPoints||0});
    if(navigator.sendBeacon)navigator.sendBeacon('/api/hit/',new Blob([data],{type:'text/plain;charset=UTF-8'}));
    else fetch('/api/hit/',{method:'POST',headers:{'content-type':'text/plain;charset=UTF-8'},body:data,keepalive:true});
  }catch(e){}
}
AL.hit=hit;window.AL=AL;
(function(){
  var done=false,moves=0,evs=['scroll','pointerdown','touchstart','keydown','mousemove','wheel'];
  function human(e){
    if(done)return;
    if(e.type==='mousemove'&&++moves<4)return;
    if(e.type==='scroll'&&(window.scrollY||0)<30)return;
    if(Date.now()-T0<600)return;
    done=true;evs.forEach(function(n){window.removeEventListener(n,human,true);});
    hit('pv');
  }
  evs.forEach(function(n){window.addEventListener(n,human,{capture:true,passive:true});});
})();
window.addEventListener('appinstalled',function(){hit('app');});

/* заявка в WhatsApp */
var f=$('#order');
if(f){f.addEventListener('submit',function(e){
  e.preventDefault();
  var v=function(n){var x=f.querySelector('[name="'+n+'"]:checked')||f.querySelector('[name="'+n+'"]:not([type=radio])');return x?x.value.trim():'';};
  var lab=function(n){var x=f.querySelector('[name="'+n+'"]');var l=x&&x.closest('.chips');l=l&&l.previousElementSibling;return l?l.textContent:'';};
  var L=[f.getAttribute('data-intro')],t;
  if(t=v('g1'))L.push(lab('g1')+': '+t);
  if(t=v('g2'))L.push(lab('g2')+': '+t);
  $$('input.fi',f).forEach(function(i){if(i.value.trim())L.push(i.closest('label').firstChild.textContent.trim()+': '+i.value.trim());});
  ev('form_whatsapp');
  var url='https://wa.me/'+AL.wa+'?text='+encodeURIComponent(L.join('\n'));hit('form');
  var w=window.open(url,'_blank','noopener');if(!w)location.href=url;
});}

/* калькулятор объёма (сыпучие материалы) */
var calc=$('#calc');
if(calc){
  var fmt=function(v){return (Math.round(v*10)/10).toLocaleString('ru-RU');};
  var num=function(id){return parseFloat(($(id).value||'').replace(',','.'))||0;};
  var run=function(){
    var m3=num('#ca')*num('#ch')/100*(1+num('#cz')/100),d=parseFloat($('#cm').value)||1.5;
    $('#co').textContent=fmt(m3)+' м³ ≈ '+fmt(m3*d)+' т';
  };
  $$('input,select',calc).forEach(function(i){i.addEventListener('input',run);});run();
}

/* консультант: грузится по клику */
var ai=$('#ai'),loading=false;
function openChat(){
  hit('chat');
  if(window.ALChat){window.ALChat.open();return;}
  if(loading)return;loading=true;
  var s=document.createElement('script');s.src='/chat.js?v='+(AL.v||'1');s.onload=function(){window.ALChat.open();};document.head.appendChild(s);
}
if(ai)ai.addEventListener('click',openChat);
try{if(sessionStorage.getItem('al_chat')==='1'&&window.matchMedia('(min-width:769px)').matches)openChat();else sessionStorage.removeItem('al_chat');}catch(e){}
})();
