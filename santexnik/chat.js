/* Aleke — консультант в чате */
(function(){
'use strict';
var AL=window.AL||{},KEY='al_chat_h',hist=[],busy=false,el={};
function ss(k,v){try{if(v===undefined)return sessionStorage.getItem(k);if(v===null)sessionStorage.removeItem(k);else sessionStorage.setItem(k,v);}catch(e){return null;}}
function esc(s){return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;');}
function ic(n){return '<svg class="ic"><use href="#i-'+n+'"/></svg>';}
function wa(t){return 'https://wa.me/'+AL.wa+'?text='+encodeURIComponent(t||AL.waText);}
function svc(s){for(var i=0;i<AL.svc.length;i++)if(AL.svc[i].s===s)return AL.svc[i];return null;}
var HELLO={santexnik:'Здравствуйте! Я помогу с сантехникой: подскажу, что делать, и передам заявку мастеру. Что случилось и в каком районе Алматы?',
  elektrik:'Здравствуйте! Я помогу с электрикой: подскажу, что делать, и передам заявку электрику. Что случилось и в каком районе Алматы?',
  perevozki:'Здравствуйте! Подскажу по сыпучим материалам и посчитаю объём. Какой материал нужен, сколько и куда привезти?'};

function rich(t){
  var h=esc(t).replace(/\*\*([^*\n]+)\*\*/g,'<b>$1</b>');
  return h.replace(/(https?:\/\/[a-z0-9.-]*(aleke\.kz|wa\.me)[^\s<)]*)/gi,function(u){return '<a href="'+u+'"'+(u.indexOf('wa.me')>-1?' target="_blank" rel="noopener"':'')+'>'+u.replace(/^https?:\/\//,'').replace(/\/$/,'')+'</a>';});
}
function parse(t,fin){
  var lead=null,cards=[],i=t.indexOf('<lead>');
  if(i>-1){var j=t.indexOf('</lead>',i);lead=j>-1?t.slice(i+6,j).trim():null;t=t.slice(0,i)+(j>-1?t.slice(j+7):'');}
  t=t.replace(/\[\[svc:([a-z0-9-]+)\]\]/g,function(_,s){if(cards.indexOf(s)<0&&svc(s))cards.push(s);return '';});
  t=t.replace(/\[\[[^\]]*$/,'').replace(/<l?e?a?d?$/,'');
  return {text:t.replace(/\n{3,}/g,'\n\n').trim(),lead:lead,cards:cards.slice(0,3)};
}
function bubble(cls,h){var d=document.createElement('div');d.className='msg '+cls;d.innerHTML=h;el.b.appendChild(d);return d;}
function waBtn(t){var a=document.createElement('a');a.className='msg-wa';a.target='_blank';a.rel='noopener';a.href=wa(t);a.innerHTML=ic('wa')+'<span>Отправить заявку в WhatsApp</span>';el.b.appendChild(a);}
function cards(list){list.forEach(function(s){var c=svc(s);if(!c)return;var d=document.createElement('div');d.className='sv';
  d.innerHTML='<b>'+esc(c.n)+'</b><p>'+esc(c.d)+'</p><div><a class="m" href="'+c.u+'">Подробнее</a><a class="w" target="_blank" rel="noopener" href="'+wa('Здравствуйте! Интересует: '+(c.n.slice(0,2)===c.n.slice(0,2).toUpperCase()?c.n:c.n.charAt(0).toLowerCase()+c.n.slice(1))+'.')+'">'+ic('wa')+'WhatsApp</a></div>';
  el.b.appendChild(d);});}
function scroll(){el.b.scrollTop=el.b.scrollHeight;}
function render(){
  el.b.innerHTML='';bubble('bot',rich(HELLO[AL.key]||HELLO.santexnik));
  hist.forEach(function(m){if(m.role==='user')bubble('me',esc(m.content));else{var p=parse(m.content,1);if(p.text)bubble('bot',rich(p.text));cards(p.cards);if(p.lead)waBtn(p.lead);}});
  el.chips.style.display=hist.length?'none':'flex';scroll();
}
function save(){ss(KEY,JSON.stringify(hist.slice(-30)));}
function mobile(){return window.matchMedia('(max-width:768px)').matches;}
function build(){
  var w=document.createElement('div');w.className='chat';w.setAttribute('role','dialog');w.setAttribute('aria-label','Консультант');
  w.innerHTML='<div class="chat-h"><div><b>Консультант '+esc(AL.brand)+'</b><span>Отвечает сразу, заявку передаёт мастеру</span></div><button class="chat-x" aria-label="Закрыть">'+ic('x')+'</button></div>'+
   '<div class="chat-b" aria-live="polite"></div><div class="chips"></div>'+
   '<form class="chat-f"><textarea rows="1" maxlength="1000" placeholder="Напишите вопрос" aria-label="Сообщение"></textarea><button class="chat-s" type="submit" aria-label="Отправить">'+ic('send')+'</button></form>'+
   '<div class="chat-m"><span>Стоимость подтверждает мастер</span><button type="button">Новый диалог</button></div>';
  document.body.appendChild(w);
  el.w=w;el.b=w.querySelector('.chat-b');el.chips=w.querySelector('.chips');el.ta=w.querySelector('textarea');el.s=w.querySelector('.chat-s');
  w.querySelector('.chat-x').addEventListener('click',close);
  w.querySelector('.chat-m button').addEventListener('click',function(){if(busy)return;hist=[];save();render();});
  w.querySelector('form').addEventListener('submit',function(e){e.preventDefault();send();});
  el.ta.addEventListener('keydown',function(e){if(e.key==='Enter'&&!e.shiftKey&&!e.isComposing&&!mobile()){e.preventDefault();send();}});
  el.ta.addEventListener('input',function(){el.ta.style.height='auto';el.ta.style.height=Math.min(el.ta.scrollHeight,120)+'px';});
  (AL.chips||[]).forEach(function(c){var b=document.createElement('button');b.type='button';b.className='chip';b.textContent=c;b.addEventListener('click',function(){el.ta.value=c;send();});el.chips.appendChild(b);});
  /* переход по ссылке сайта — закрываем чат, чтобы открылась страница */
  w.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href')||'';
    if(h.charAt(0)==='/'){ss('al_chat',null);document.body.classList.remove('lock');w.classList.remove('on');if(history.state&&history.state.alChat){e.preventDefault();location.replace(a.href);}}});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'&&w.classList.contains('on'))close();});
  window.addEventListener('popstate',function(){if(w.classList.contains('on'))close(true);});
  try{hist=JSON.parse(ss(KEY)||'[]');}catch(e){hist=[];}
  render();
}
function send(){
  var t=el.ta.value.trim();if(!t||busy)return;
  el.ta.value='';el.ta.style.height='auto';
  hist.push({role:'user',content:t});save();bubble('me',esc(t));el.chips.style.display='none';
  busy=true;el.s.disabled=true;var b=bubble('bot','…');scroll();var full='';
  fetch('/api/chat/',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({page:location.pathname,messages:hist.slice(-16)})})
  .then(function(r){if(!r.ok||!r.body)throw 0;var rd=r.body.getReader(),dec=new TextDecoder();
    function pump(){return rd.read().then(function(x){if(x.done)return;full+=dec.decode(x.value,{stream:true});b.innerHTML=rich(parse(full).text||'…');scroll();return pump();});}
    return pump();})
  .then(function(){full=full.trim();if(!full)throw 0;var p=parse(full,1);if(p.text)b.innerHTML=rich(p.text);else b.remove();cards(p.cards);if(p.lead)waBtn(p.lead);hist.push({role:'assistant',content:full});save();})
  .catch(function(){b.innerHTML=esc('Не получилось ответить. Позвоните или напишите в WhatsApp — ответим сразу.');waBtn();hist.pop();save();})
  .then(function(){busy=false;el.s.disabled=false;scroll();if(!mobile())el.ta.focus();});
}
function open(){if(!el.w)build();el.w.classList.add('on');ss('al_chat','1');if(mobile()){document.body.classList.add('lock');try{history.pushState({alChat:1},'');}catch(e){}}else el.ta.focus();scroll();}
function close(fromPop){el.w.classList.remove('on');ss('al_chat',null);document.body.classList.remove('lock');if(fromPop!==true&&mobile()&&history.state&&history.state.alChat){try{history.back();}catch(e){}}}
window.ALChat={open:open,close:close};
})();
