/* Aleke — общий скрипт сайтов */
(function(){
'use strict';
var AL=window.AL||{};
function $(s,r){return (r||document).querySelector(s);}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s));}

/* меню */
var dr=$('#drawer');
$('#burger').addEventListener('click',function(){dr.classList.add('on');document.body.classList.add('lock');});
$('#drawerX').addEventListener('click',function(){dr.classList.remove('on');document.body.classList.remove('lock');});
$$('a',dr).forEach(function(a){a.addEventListener('click',function(){dr.classList.remove('on');document.body.classList.remove('lock');});});

/* наверх и назад */
var up=$('#up');
function onS(){up.classList.toggle('on',window.scrollY>400);}
window.addEventListener('scroll',onS,{passive:true});onS();
up.addEventListener('click',function(){window.scrollTo({top:0,behavior:'smooth'});});
$$('[data-back]').forEach(function(b){b.addEventListener('click',function(e){
  if(document.referrer&&document.referrer.indexOf(location.origin)===0&&history.length>1){e.preventDefault();history.back();}
});});

/* конверсии: звонки и WhatsApp (Google тег добавляется, когда будет ID) */
document.addEventListener('click',function(e){
  var a=e.target.closest&&e.target.closest('a[href^="tel:"],a[href*="wa.me/"]');
  if(!a)return;
  var kind=a.href.indexOf('tel:')===0?'call':'whatsapp';
  if(typeof gtag==='function'){gtag('event','lead_'+kind);if(AL.conv)gtag('event','conversion',{send_to:AL.conv,transport_type:'beacon'});}
},true);

/* калькулятор объёма (сыпучие материалы) */
var calc=$('#calc');
if(calc){
  var f=function(v){return (Math.round(v*10)/10).toLocaleString('ru-RU');};
  var run=function(){
    var a=parseFloat($('#ca').value.replace(',','.'))||0,h=parseFloat($('#ch').value.replace(',','.'))||0,z=parseFloat($('#cz').value.replace(',','.'))||0,d=parseFloat($('#cm').value)||1.5;
    var m3=a*h/100*(1+z/100);
    $('#co').textContent=f(m3)+' м³ ≈ '+f(m3*d)+' т';
  };
  $$('input,select',calc).forEach(function(i){i.addEventListener('input',run);});run();
}

/* чат: грузится по клику */
var ai=$('#ai'),loading=false;
function openChat(){
  if(window.ALChat){window.ALChat.open();return;}
  if(loading)return;loading=true;
  var s=document.createElement('script');s.src='/chat.js?v='+(AL.v||'1');s.onload=function(){window.ALChat.open();};document.head.appendChild(s);
}
ai.addEventListener('click',openChat);
try{if(sessionStorage.getItem('al_chat')==='1'&&window.matchMedia('(min-width:769px)').matches)openChat();else sessionStorage.removeItem('al_chat');}catch(e){}
})();
