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
  if(a)ev(a.href.indexOf('tel:')===0?'click_call':'click_whatsapp');
},true);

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
  var url='https://wa.me/'+AL.wa+'?text='+encodeURIComponent(L.join('\n'));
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
  if(window.ALChat){window.ALChat.open();return;}
  if(loading)return;loading=true;
  var s=document.createElement('script');s.src='/chat.js?v='+(AL.v||'1');s.onload=function(){window.ALChat.open();};document.head.appendChild(s);
}
if(ai)ai.addEventListener('click',openChat);
try{if(sessionStorage.getItem('al_chat')==='1'&&window.matchMedia('(min-width:769px)').matches)openChat();else sessionStorage.removeItem('al_chat');}catch(e){}
})();
