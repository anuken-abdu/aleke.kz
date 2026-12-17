#!/usr/bin/env python3
"""Генератор трёх сайтов Aleke (Алматы): santexnik, elektrik, perevozki.
Запуск из корня репозитория:  python3 _build/build.py
Каждая папка (santexnik/, elektrik/, perevozki/) — отдельный проект Vercel (Root Directory).
"""
import os, re, json, html, hashlib, shutil, sys
sys.path.insert(0, os.path.dirname(__file__))
from content import *

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, '_build')
TODAY = '2026-12-18'
E = html.escape
NB = '\u00a0'

# --------------------------------------------------------------------------- типографика
_short = re.compile(r'(?<![\w-])([А-Яа-яЁё]{1,2})\s+(?=\S)')
def typo(s):
    if not isinstance(s, str):
        return s
    s = _short.sub(lambda m: m.group(1) + NB, s)
    s = re.sub(r'(\d)-(\d)', '\\1\u2011\\2', s)
    return s.replace(' —', NB + '—')

def lc(s):
    return s[:1].lower() + s[1:] if s[:2] != s[:2].upper() else s

def T(s):
    return E(typo(s))

# --------------------------------------------------------------------------- темы
THEMES = {
    'santexnik': dict(
        fonts=[('Onest', 'onest', [400, 600, 800])], head='Onest', body='Onest',
        color='#0A6FB5', css='''
:root{--bg:#F5F8FB;--bg2:#FFFFFF;--bg3:#EAF1F7;--ink:#0B2239;--ink2:#40566B;--mute:#7A8C9E;--line:#DCE6EF;--acc:#0A6FB5;--acc2:#0E8FD6;--accink:#FFFFFF;--wa:#1FA855;--r:16px;--hf:'Onest';--bf:'Onest';--hw:800;--htt:none;--hls:-.02em}
.hero{background:linear-gradient(180deg,#FFFFFF 0%,#EEF4FA 100%);border-bottom:1px solid var(--line)}
.hero::after{content:'';position:absolute;inset:auto 0 0 0;height:180px;background:repeating-linear-gradient(170deg,transparent 0 22px,rgba(10,111,181,.045) 22px 23px);pointer-events:none}
.card{background:var(--bg2)}
'''),
    'elektrik': dict(
        fonts=[('Unbounded', 'unbounded', [500, 700]), ('Golos Text', 'golos-text', [400, 600])], head='Unbounded', body='Golos Text',
        color='#FFD21F', css='''
:root{--bg:#111315;--bg2:#181B1F;--bg3:#20242A;--ink:#F4F5F6;--ink2:#BAC1C9;--mute:#8A929B;--line:#2A2F36;--acc:#FFD21F;--acc2:#FFE066;--accink:#111315;--wa:#22B35E;--r:6px;--hf:'Unbounded';--bf:'Golos Text';--hw:700;--htt:none;--hls:-.01em}
.hero{background:radial-gradient(1200px 500px at 85% -10%,rgba(255,210,31,.10),transparent 60%),var(--bg)}
.hero::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 79px,rgba(255,255,255,.03) 79px 80px);pointer-events:none}
.card{background:var(--bg2)}
.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:0;border-top:1px solid var(--line)}
.grid .card{border:0;border-bottom:1px solid var(--line);border-radius:0;background:none;padding:26px 24px 24px 0}
.grid .card:nth-child(even){padding-left:24px;border-left:1px solid var(--line)}
.grid .card:hover{transform:none}
.grid .card h3{font-size:17px}
.step h3,.card h3,.arts b{font-size:17px}
@media(max-width:768px){.grid{grid-template-columns:1fr}.grid .card,.grid .card:nth-child(even){padding:22px 0;border-left:0}}
'''),
    'perevozki': dict(
        fonts=[('Oswald', 'oswald', [500, 700]), ('IBM Plex Sans', 'ibm-plex-sans', [400, 600])], head='Oswald', body='IBM Plex Sans',
        color='#C4561E', css='''
:root{--bg:#F3EEE6;--bg2:#FBF8F3;--bg3:#E8E0D4;--ink:#2A211B;--ink2:#5A4C40;--mute:#8C7D70;--line:#DCD2C4;--acc:#C4561E;--acc2:#D96A2F;--accink:#FFFFFF;--wa:#1FA855;--r:2px;--hf:'Oswald';--bf:'IBM Plex Sans';--hw:700;--htt:uppercase;--hls:.01em}
.hero{background:var(--ink);color:#F3EEE6}
.hero .lead{color:#D8CCBD}.hero .h1{color:#FBF8F3}
.hero::after{content:'';position:absolute;inset:0;background:repeating-linear-gradient(135deg,transparent 0 14px,rgba(243,238,230,.035) 14px 15px);pointer-events:none}
.hero .btn-ghost{color:#FBF8F3;border-color:rgba(243,238,230,.35)}
.hero .hero-pick a{color:#FBF8F3;border-color:rgba(243,238,230,.15)}
.hero .hero-pick a span{color:#E0793F}
.card{background:var(--bg2)}
.grid{grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.card{border-left:4px solid var(--acc)}
.card h3{font-size:22px}
@media(max-width:1024px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:768px){.grid{grid-template-columns:1fr}}
'''),
}

BASE_CSS = r'''
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:var(--bf),-apple-system,'Segoe UI',Roboto,Arial,sans-serif;background:var(--bg);color:var(--ink);font-size:16px;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
img,svg{display:block;max-width:100%}
.ic{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round;flex-shrink:0}
h1,h2,h3,.h1{font-family:var(--hf),var(--bf),sans-serif;font-weight:var(--hw);text-transform:var(--htt);letter-spacing:var(--hls);line-height:1.15;text-wrap:balance}
p,li,.a,.calc-note,.svc-s,.card p{text-wrap:pretty}
.wrap{width:100%;max-width:1240px;margin:0 auto;padding:0 24px}
@media(min-width:1600px){.wrap{max-width:1440px}}
@media(min-width:2200px){.wrap{max-width:1680px}}
.sec{padding:84px 0}
.sec-alt{background:var(--bg3)}
.sec-h{font-size:clamp(26px,3.2vw,40px);margin-bottom:12px}
.sec-d{color:var(--ink2);max-width:720px;margin-bottom:36px;text-wrap:balance}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:54px;padding:0 26px;border-radius:var(--r);font-weight:700;font-size:15px;transition:transform .2s,background .2s,border-color .2s,color .2s;white-space:nowrap}
.btn:hover{transform:translateY(-1px)}
.btn-acc{background:var(--acc);color:var(--accink)}
.btn-acc:hover{background:var(--acc2)}
.btn-wa{background:var(--wa);color:#fff}
.btn-ghost{border:1.5px solid var(--line);color:var(--ink)}
.btn-ghost:hover{border-color:var(--acc);color:var(--acc)}
/* header */
.top{position:sticky;top:0;z-index:50;background:var(--bg2);border-bottom:1px solid var(--line)}
.top-in{display:flex;align-items:center;justify-content:space-between;gap:20px;height:70px}
.logo{display:flex;flex-direction:column;line-height:1.05}
.logo b{font-family:var(--hf),sans-serif;font-weight:var(--hw);text-transform:var(--htt);font-size:20px;letter-spacing:var(--hls)}
.logo span{font-size:12px;color:var(--mute);margin-top:3px}
.nav{display:flex;gap:28px;font-size:14.5px;font-weight:600;color:var(--ink2)}
.nav a:hover{color:var(--acc)}
.top-r{display:flex;align-items:center;gap:12px}
.top-tel{font-weight:700;font-size:16px;white-space:nowrap}
.top-tel:hover{color:var(--acc)}
.burger{display:none;width:44px;height:44px;align-items:center;justify-content:center;border:1.5px solid var(--line);border-radius:var(--r)}
.drawer{position:fixed;inset:0;z-index:60;background:var(--bg2);padding:20px 24px 30px;display:none;flex-direction:column;overflow-y:auto}
.drawer.on{display:flex}
.drawer-h{display:flex;justify-content:space-between;align-items:center;margin-bottom:20px}
.drawer a.dl{display:block;padding:15px 0;border-bottom:1px solid var(--line);font-weight:600;font-size:17px}
.drawer .btn{margin-top:14px;width:100%}
/* hero */
.hero{position:relative;overflow:hidden;padding:72px 0 80px}
.hero-g{position:relative;z-index:1;display:grid;grid-template-columns:1.15fr .85fr;gap:56px;align-items:center}
.h1{font-size:clamp(34px,5vw,64px);margin-bottom:18px}
.lead{font-size:clamp(16px,1.5vw,19px);color:var(--ink2);max-width:620px;margin-bottom:30px}
.hero-cta{display:flex;flex-wrap:wrap;gap:12px}
.hero-tel{display:block;font-family:var(--hf),sans-serif;font-weight:var(--hw);font-size:clamp(24px,2.6vw,32px);margin-top:26px;letter-spacing:var(--hls)}
.hero-pick{display:flex;flex-direction:column}
.hero-pick a{display:flex;justify-content:space-between;align-items:center;gap:16px;padding:17px 4px;border-bottom:1px solid var(--line);font-weight:600;font-size:16.5px;transition:color .2s,padding .2s}
.hero-pick a:first-child{border-top:1px solid var(--line)}
.hero-pick a span{display:flex;color:var(--acc);opacity:.55;transition:opacity .2s,transform .2s}.hero-pick a span svg{width:18px;height:18px}.hero-pick a:hover span{opacity:1;transform:translateX(3px)}
.hero-pick a:hover{color:var(--acc);padding-left:10px}
/* services */
.grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px}
.card{display:flex;flex-direction:column;border:1px solid var(--line);border-radius:var(--r);padding:26px 26px 24px;transition:border-color .2s,transform .2s}
.card:hover{border-color:var(--acc);transform:translateY(-2px)}
.card h3{font-size:19px;margin-bottom:8px}
.card p{color:var(--ink2);font-size:14.5px;flex:1}
.card .more{margin-top:16px;font-size:13.5px;font-weight:700;color:var(--acc);display:inline-flex;gap:6px;align-items:center}
.card .more .ic{width:15px;height:15px}
/* steps (без нумерации и иконок) */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;border-top:1px solid var(--line)}
.step{padding:30px 28px 6px 0}
.step+.step{padding-left:28px;border-left:1px solid var(--line)}
.step h3{font-size:18px;margin-bottom:8px}
.step h3::before{content:'';display:block;width:28px;height:2px;background:var(--acc);margin-bottom:16px}
.step p{color:var(--ink2);font-size:14.5px}
/* districts */
.dist{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.dist a{padding:15px 18px;border:1px solid var(--line);border-radius:var(--r);font-weight:600;font-size:15px;background:var(--bg2);transition:border-color .2s,color .2s}
.dist a:hover{border-color:var(--acc);color:var(--acc)}
/* faq */
.faq{display:grid;gap:10px;max-width:920px}
.faq details{border:1px solid var(--line);border-radius:var(--r);background:var(--bg2)}
.faq details[open]{border-color:var(--acc)}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:18px 20px;font-weight:600;font-size:16px;text-wrap:balance}
.faq summary::-webkit-details-marker{display:none}
.faq summary .ic{transition:transform .2s;color:var(--acc)}
.faq details[open] summary .ic{transform:rotate(180deg)}
.faq .a{padding:0 20px 18px;color:var(--ink2);font-size:15px;max-width:820px;text-wrap:balance}
/* articles */
.arts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.arts a{display:block;padding:26px;border:1px solid var(--line);border-radius:var(--r);background:var(--bg2);transition:border-color .2s}
.arts a:hover{border-color:var(--acc)}
.arts b{display:block;font-family:var(--hf),sans-serif;font-weight:var(--hw);text-transform:var(--htt);font-size:19px;line-height:1.3;margin-bottom:8px;text-wrap:balance}
.arts span{color:var(--ink2);font-size:14.5px}
/* contact */
.cta{border:1px solid var(--line);border-radius:var(--r);background:var(--bg2);padding:44px;display:grid;grid-template-columns:1.2fr .8fr;gap:40px;align-items:center}
.cta h2{font-size:clamp(24px,2.6vw,34px);margin-bottom:10px}
.cta p{color:var(--ink2)}
.cta-b{display:flex;flex-direction:column;gap:12px}
.cta-b .btn{width:100%}
/* inner pages */
.page{padding:36px 0 70px}
.crumbs{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin-bottom:28px}
.back{display:inline-flex;align-items:center;gap:8px;height:40px;padding:0 16px 0 12px;border:1.5px solid var(--line);border-radius:var(--r);font-weight:700;font-size:14px}
.back:hover{border-color:var(--acc);color:var(--acc)}
.back .ic{width:16px;height:16px}
.crumbs ol{list-style:none;display:flex;flex-wrap:wrap;gap:8px;font-size:13px;color:var(--mute)}
.crumbs li+li::before{content:'/';margin-right:8px;opacity:.6}
.crumbs a:hover{color:var(--acc)}
.pg{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:48px;align-items:start}
.pg h1{font-size:clamp(30px,4vw,48px);margin-bottom:18px}
.pg .lead{margin-bottom:30px}
.rows{border-top:1px solid var(--line);margin-bottom:40px}
.rows li{list-style:none;padding:15px 0;border-bottom:1px solid var(--line);font-size:16px}
.pg h2{font-size:clamp(22px,2.4vw,30px);margin:8px 0 16px}
.side{position:sticky;top:94px;border:1px solid var(--line);border-radius:var(--r);background:var(--bg2);padding:28px}
.side h3{font-size:20px;margin-bottom:8px}
.side p{color:var(--ink2);font-size:14.5px;margin-bottom:18px}
.side .btn{width:100%;margin-bottom:10px}
.side-tel{display:block;text-align:center;font-weight:700;font-size:18px;margin-top:6px}
.prose p{color:var(--ink2);font-size:16.5px;margin-bottom:16px;max-width:760px}
.prose h2{margin-top:30px}
.rel{display:flex;flex-wrap:wrap;gap:10px;margin-top:6px}
.rel a{padding:11px 16px;border:1px solid var(--line);border-radius:var(--r);font-weight:600;font-size:14px;background:var(--bg2)}
.rel a:hover{border-color:var(--acc);color:var(--acc)}
/* footer */
.foot{border-top:1px solid var(--line);padding:44px 0 34px;background:var(--bg2);font-size:14px;color:var(--ink2)}
.foot-g{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:36px;margin-bottom:30px}
.foot b{display:block;color:var(--ink);font-size:15px;margin-bottom:12px}
.foot a{display:block;padding:4px 0}
.foot a:hover{color:var(--acc)}
.foot-bot{display:flex;justify-content:space-between;gap:20px;flex-wrap:wrap;padding-top:22px;border-top:1px solid var(--line);font-size:13px;color:var(--mute);padding-right:190px}
/* floats */
.floats{position:fixed;right:20px;bottom:22px;z-index:70;display:flex;flex-direction:column;align-items:flex-end;gap:10px}
.fl{width:52px;height:52px;border-radius:50%;display:flex;align-items:center;justify-content:center;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.fl-up{background:var(--bg2);border:1px solid var(--line);opacity:0;pointer-events:none;transition:opacity .2s}
.fl-up.on{opacity:1;pointer-events:auto}
.fl-ai{width:auto;padding:0 20px 0 16px;gap:9px;border-radius:50px;background:var(--acc);color:var(--accink);font-weight:700;font-size:14px}
.fl-wa{background:var(--wa);color:#fff}
.fl .ic{width:22px;height:22px}
/* calculator (сыпучие) */
.calc{display:grid;grid-template-columns:repeat(4,minmax(0,1fr)) 1.2fr;gap:12px;align-items:end;border:1px solid var(--line);background:var(--bg2);padding:24px;border-radius:var(--r)}
.calc label{display:flex;flex-direction:column;gap:6px;min-width:0;font-size:13px;font-weight:600;color:var(--ink2)}
.calc input,.calc select{width:100%;min-width:0;height:50px;border:1.5px solid var(--line);border-radius:var(--r);background:var(--bg);padding:0 12px;font:inherit;font-size:16px;color:var(--ink)}
.calc input:focus,.calc select:focus{outline:none;border-color:var(--acc)}
.calc-out{height:50px;display:flex;align-items:center;justify-content:center;background:var(--ink);color:var(--bg2);border-radius:var(--r);font-family:var(--hf),sans-serif;font-weight:var(--hw);font-size:18px;letter-spacing:.02em;text-align:center;padding:0 10px}
.calc-note{grid-column:1/-1;font-size:13px;color:var(--mute)}
/* chat */
.chat{position:fixed;right:20px;bottom:22px;z-index:90;width:390px;height:min(620px,calc(100dvh - 44px));display:none;flex-direction:column;background:var(--bg2);border:1px solid var(--line);border-radius:18px;box-shadow:0 24px 70px rgba(0,0,0,.28);overflow:hidden;color:var(--ink)}
.chat.on{display:flex}
.chat-h{display:flex;align-items:center;gap:12px;padding:14px 12px 14px 18px;border-bottom:1px solid var(--line)}
.chat-h div{flex:1;min-width:0}
.chat-h b{display:block;font-size:15px}
.chat-h span{display:block;font-size:12px;color:var(--mute)}
.chat-x{width:38px;height:38px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:var(--ink2)}
.chat-b{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:16px;display:flex;flex-direction:column;gap:10px;background:var(--bg)}
.msg{max-width:86%;padding:11px 14px;border-radius:14px;font-size:14.5px;line-height:1.55;white-space:pre-wrap;word-wrap:break-word}
.msg.bot{align-self:flex-start;background:var(--bg2);border:1px solid var(--line);border-bottom-left-radius:4px}
.msg.me{align-self:flex-end;background:var(--acc);color:var(--accink);border-bottom-right-radius:4px}
.msg a{color:var(--acc);text-decoration:underline}
.msg.me a{color:inherit}
.msg-wa{align-self:flex-start;display:inline-flex;align-items:center;gap:9px;background:var(--wa);color:#fff;padding:11px 16px;border-radius:12px;font-size:14px;font-weight:700}
.msg-wa .ic{width:18px;height:18px}
.sv{align-self:stretch;border:1px solid var(--line);border-radius:12px;background:var(--bg2);padding:14px 16px}
.sv b{display:block;font-size:15px;margin-bottom:4px}
.sv p{font-size:13px;color:var(--ink2);margin-bottom:10px}
.sv div{display:flex;gap:8px}
.sv a{flex:1;height:38px;display:flex;align-items:center;justify-content:center;gap:6px;border-radius:10px;font-size:13px;font-weight:700;white-space:nowrap}
.sv .m{border:1.5px solid var(--line)}
.sv .w{background:var(--wa);color:#fff}
.sv .w .ic{width:15px;height:15px}
.chips{display:flex;gap:8px;overflow-x:auto;padding:10px 16px;scrollbar-width:none;background:var(--bg)}
.chips::-webkit-scrollbar{display:none}
.chip{flex:0 0 auto;padding:8px 14px;border:1.5px solid var(--line);border-radius:50px;font-size:13px;font-weight:600;background:var(--bg2)}
.chip:hover{border-color:var(--acc);color:var(--acc)}
.chat-f{display:flex;gap:8px;align-items:flex-end;padding:10px 12px;border-top:1px solid var(--line)}
.chat-f textarea{flex:1;resize:none;max-height:120px;min-height:44px;padding:11px 14px;background:var(--bg);border:1.5px solid var(--line);border-radius:12px;color:var(--ink);font:inherit;font-size:16px;line-height:1.4;outline:none}
.chat-f textarea:focus{border-color:var(--acc)}
.chat-s{width:44px;height:44px;flex-shrink:0;border-radius:12px;display:flex;align-items:center;justify-content:center;background:var(--acc);color:var(--accink)}
.chat-s:disabled{opacity:.45}
.chat-m{display:flex;justify-content:space-between;gap:10px;padding:0 14px 10px;font-size:11px;color:var(--mute)}
.chat-m button{color:var(--acc);font-size:11px;font-weight:700;white-space:nowrap}
body.lock{overflow:hidden}
@media(max-width:1024px){
  .nav{display:none}.burger{display:flex}
  .hero-g,.pg,.cta{grid-template-columns:1fr}
  .grid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .dist{grid-template-columns:repeat(2,minmax(0,1fr))}
  .side{position:static}
  .calc{grid-template-columns:repeat(2,minmax(0,1fr))}
  .calc-out{grid-column:1/-1}
}
@media(max-width:768px){
  .wrap{padding:0 16px}
  .sec{padding:56px 0}
  .top-in{height:62px}
  .top-tel{display:none}
  .hero{padding:40px 0 48px}
  .hero-g{gap:30px}
  .hero-cta .btn{flex:1 1 100%}
  .grid,.arts{grid-template-columns:1fr}
  .steps{grid-template-columns:1fr}
  .step,.step+.step{padding:22px 0 4px;border-left:0}
  .step+.step{border-top:1px solid var(--line)}
  .cta{padding:28px 20px}
  .foot-g{grid-template-columns:1fr;gap:24px}
  .foot-bot{padding-right:0;padding-bottom:80px}
  .fl-ai{padding:0;width:52px;justify-content:center}
  .fl-ai span{display:none}
  .chat{inset:0;width:100%;height:100dvh;border-radius:0;border:0}
  .chat-h{padding-top:max(14px,env(safe-area-inset-top))}
  .chat-m{padding-bottom:max(10px,env(safe-area-inset-bottom))}
  .calc{grid-template-columns:1fr 1fr;padding:18px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;scroll-behavior:auto!important}}
'''

SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-phone" viewBox="0 0 24 24"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.8 2z"/></symbol>
<symbol id="i-wa" viewBox="0 0 24 24"><path d="M20.5 3.5A11 11 0 0 0 3.2 16.8L2 22l5.3-1.2A11 11 0 1 0 20.5 3.5z"/><path d="M8.5 8.8c.3 1.6 1.2 3.2 2.5 4.4 1.3 1.2 2.9 2 4.5 2.3l1.3-1.4-2-1-.9.8a6 6 0 0 1-2.6-2.6l.8-.9-1-2z"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M21 12a8.5 8.5 0 0 1-12.3 7.6L3 21l1.5-5.2A8.5 8.5 0 1 1 21 12z"/><path d="M8.5 12h.01M12 12h.01M15.5 12h.01"/></symbol>
<symbol id="i-send" viewBox="0 0 24 24"><path d="M22 2 11 13M22 2l-7 20-4-9-9-4z"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="m6 15 6-6 6 6"/></symbol>
<symbol id="i-left" viewBox="0 0 24 24"><path d="m15 18-6-6 6-6"/></symbol>
<symbol id="i-right" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-chev" viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></symbol>
</svg>'''

def ic(n):
    return f'<svg class="ic"><use href="#i-{n}"/></svg>'

def kz_phone_link():
    return f'tel:{PHONE}'

# --------------------------------------------------------------------------- ключевые слова для бота
KEYS = {
    'santexnik': {
        'ustranenie-zasorov': 'засор|забил|забит|не уходит вода|не сливается|прочист|пробк|вантуз',
        'ustanovka-unitaza': 'унитаз|инсталляц|бачок|бачк',
        'ustanovka-smesitelya': 'смесител|кран(?!т)|капает|гигиенич|душевая стойк',
        'ustanovka-rakoviny-i-vanny': 'раковин|ванн(?!ой)|ванна|душев(ая|ую) кабин|поддон|сифон',
        'ustanovka-boylera': 'бойлер|водонагрев|накипь|тэн',
        'podklyuchenie-stiralnoy-mashiny': 'стиральн|посудомо|стиралк|посудомойк',
        'zamena-trub': 'замен\\w* труб|трубы|разводк|полипропилен|стояк',
        'ustranenie-protechek': 'теч[её]т|течь|протеч|протека|потоп|затопил|прорвал|капает с|лопнул',
        'otoplenie-i-radiatory': 'радиатор|батаре|отоплен|полотенцесуш',
        'schetchiki-vody': 'счётчик|счетчик|прибор учёта|прибор учета',
        'kanalizatsiya': 'канализац|запах|воняет|лежак',
        'santehnika-v-chastnom-dome': 'частн\\w* дом|коттедж|насос|септик|дача|дачу',
    },
    'elektrik': {
        'rozetki-i-vyklyuchateli': 'розетк|выключател|искрит розетк',
        'zamena-provodki': 'проводк|кабел|алюмини|штроб|новостройк',
        'lyustry-i-svetilniki': 'люстр|светильник|лампоч|освещен|подсветк|led|бра|свет не',
        'elektroshchit-i-avtomaty': 'щит|щиток|автомат(?!ически)|узо|дифавтомат|реле напряж',
        'poisk-neispravnostey': 'выбива|нет света|пропал свет|не работает свет|замыкан|бь[её]т ток|пахнет гор|искрит|коротит|обрыв',
        'podklyuchenie-plity': 'плит|варочн|духов|подключить технику|кондиционер',
        'schetchik-elektroenergii': 'счётчик|счетчик',
        'teplyy-pol': 'т[её]пл\\w* пол',
        'elektrika-v-chastnom-dome': 'частн\\w* дом|коттедж|участок|заземлен|двор|баня|гараж',
        'elektrika-v-ofise': 'офис|магазин|кафе|ресторан|помещени|склад',
    },
    'perevozki': {
        'pesok': 'песок|песка|песку|песк',
        'shcheben': 'щеб[её]н|щебн|щебеня|фракци|5-20|20-40|40-70|5-10',
        'otsev': 'отсев',
        'pgs': 'пгс|опгс|песчано-грав|пескограв',
        'gravii': 'гравий|гравия|грави',
        'keramzit': 'керамзит',
        'chernozem': 'чернозем|чернозём|плодородн|газон|огород|клумб',
        'glina': 'глин',
        'grunt-dlya-podsypki': 'грунт|подсыпк|подсыпать|засыпк|планировк|поднять участ',
        'butovyy-kamen': 'бут|бутов|камень для|габион',
        'asfaltovaya-kroshka': 'асфальт|крошк',
        'dostavka-samosvalom': 'самосвал|камаз|доставк|привез|машин[уаы]',
    },
}
DENSITY = {'pesok': 1.5, 'shcheben': 1.4, 'otsev': 1.45, 'pgs': 1.65, 'gravii': 1.6, 'keramzit': 0.4, 'chernozem': 1.2, 'glina': 1.5, 'grunt-dlya-podsypki': 1.6, 'butovyy-kamen': 1.5, 'asfaltovaya-kroshka': 1.3}

SECTION = {'santexnik': 'uslugi', 'elektrik': 'uslugi', 'perevozki': 'materialy'}
SEC_NAME = {'santexnik': 'Услуги', 'elektrik': 'Услуги', 'perevozki': 'Материалы'}

# --------------------------------------------------------------------------- страницы
class Site:
    def __init__(self, key):
        self.key = key
        self.c = SITES[key]
        self.t = THEMES[key]
        self.url = 'https://' + self.c['domain']
        self.out = os.path.join(ROOT, key)
        self.sec = SECTION[key]

    def surl(self, s, abs_=False):
        u = f'/{self.sec}/{s["slug"]}/'
        return self.url + u if abs_ else u

    def durl(self, d, abs_=False):
        u = f'/rayony/{d[0]}/'
        return self.url + u if abs_ else u

    def aurl(self, a, abs_=False):
        u = f'/stati/{a["slug"]}/'
        return self.url + u if abs_ else u

    def wa(self, text=None):
        from urllib.parse import quote
        return f'https://wa.me/{WA}?text=' + quote(text or self.c['wa_text'])

    # ----- общие куски
    def org(self):
        typ = {'santexnik': 'Plumber', 'elektrik': 'Electrician', 'perevozki': 'HomeAndConstructionBusiness'}[self.key]
        return {'@type': typ, '@id': self.url + '/#org', 'name': self.c['brand'], 'url': self.url + '/',
                'image': self.url + '/og.png', 'logo': self.url + '/icon-512.png', 'description': self.c['about'], 'telephone': PHONE,
                'address': {'@type': 'PostalAddress', 'addressLocality': 'Алматы', 'addressCountry': 'KZ'},
                'areaServed': [{'@type': 'City', 'name': 'Алматы'}] + [{'@type': 'AdministrativeArea', 'name': f'{d[1]} район, Алматы'} for d in DISTRICTS],
                'knowsLanguage': ['ru', 'kk'],
                'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': SEC_NAME[self.key], 'itemListElement': [
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['h'], 'url': self.surl(s, True)}} for s in self.c['services']]}}

    def head(self, title, desc, path, ld, extra=''):
        fonts = ''
        for fam, fid, ws in self.t['fonts']:
            for w in ws:
                for sub, rng in (('cyrillic', 'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'), ('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')):
                    fonts += f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(/fonts/{fid}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}\n"
        pre_font = f'<link rel="preload" href="/fonts/{self.t["fonts"][0][1]}-cyrillic-{self.t["fonts"][0][2][-1]}-normal.woff2" as="font" type="font/woff2" crossorigin />'
        canon = self.url + path
        return f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}" />
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
<link rel="canonical" href="{canon}" />
<meta name="theme-color" content="{self.t['color']}" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="apple-touch-icon" href="/icon-192.png" />
<link rel="manifest" href="/manifest.webmanifest" />
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="{E(self.c['brand'])}" />
<meta property="og:title" content="{E(title)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:url" content="{canon}" />
<meta property="og:image" content="{self.url}/og.png" />
<meta property="og:locale" content="ru_RU" />
<meta name="twitter:card" content="summary_large_image" />
{pre_font}
<style>{fonts}</style>
<link rel="stylesheet" href="/site.css?v={self.css_v}" />
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(',', ':'))}</script>
{extra}</head>
<body>
{SPRITE}
'''

    def header(self):
        c = self.c
        nav = [(f'/#{self.sec}', SEC_NAME[self.key]), ('/#rayony', 'Районы'), ('/#voprosy', 'Вопросы'), ('/#stati', 'Статьи'), ('/#kontakty', 'Контакты')]
        n = ''.join(f'<a href="{h}">{t}</a>' for h, t in nav)
        d = ''.join(f'<a class="dl" href="{h}">{t}</a>' for h, t in [('/', 'Главная')] + nav)
        return f'''<header class="top"><div class="wrap top-in">
  <a href="/" class="logo" aria-label="{E(c['brand'])}"><b>{E(c['short'])}</b><span>Aleke, Алматы</span></a>
  <nav class="nav">{n}</nav>
  <div class="top-r"><a class="top-tel" href="tel:{PHONE}">{PHONE_FMT}</a><button class="burger" id="burger" aria-label="Меню">{ic('menu')}</button></div>
</div></header>
<div class="drawer" id="drawer"><div class="drawer-h"><a href="/" class="logo"><b>{E(c['short'])}</b><span>Aleke, Алматы</span></a><button class="burger" style="display:flex" id="drawerX" aria-label="Закрыть">{ic('x')}</button></div>
{d}<a class="btn btn-acc" href="tel:{PHONE}">{ic('phone')}{PHONE_FMT}</a><a class="btn btn-wa" href="{self.wa()}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a></div>
'''

    def footer(self):
        c = self.c
        svc = ''.join(f'<a href="{self.surl(s)}">{E(s["name"])}</a>' for s in c['services'][:7])
        other = ''.join(f'<a href="https://{SITES[k]["domain"]}/">{E({"santexnik":"Сантехник","elektrik":"Электрик","perevozki":"Сыпучие материалы"}[k])} в Алматы</a>' for k in SITES if k != self.key)
        kb = dict(key=self.key, v=self.js_v, wa=WA, waText=c['wa_text'], chips=c['chips'], brand=c['brand'], who=c['who'],
                  svc=[dict(s=s['slug'], n=s['name'], d=s['short'], u=self.surl(s)) for s in c['services']])
        return f'''<footer class="foot"><div class="wrap">
  <div class="foot-g">
    <div><b>{E(c['brand'])}</b><p>{T(c['lead'])}</p><a href="tel:{PHONE}" style="font-weight:700;color:var(--ink);margin-top:10px">{PHONE_FMT}</a><a href="{self.wa()}" target="_blank" rel="noopener">WhatsApp</a></div>
    <div><b>{SEC_NAME[self.key]}</b>{svc}</div>
    <div><b>Другие услуги Aleke</b>{other}<a href="https://aleke.kz/">Все мастера Aleke</a></div>
  </div>
  <div class="foot-bot"><span>© 2026 {E(c['brand'])}, Алматы</span><span>Разработка сайта — <a href="https://www.anuken.kz/" target="_blank" rel="noopener" style="display:inline">Anuken</a></span></div>
</div></footer>
<div class="floats">
  <button class="fl fl-up" id="up" aria-label="Наверх">{ic('up')}</button>
  <button class="fl fl-ai" id="ai" aria-label="Задать вопрос">{ic('chat')}<span>Задать вопрос</span></button>
  <a class="fl fl-wa" href="{self.wa()}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic('wa')}</a>
</div>
<script>window.AL={json.dumps(kb, ensure_ascii=False)};</script>
<script src="/site.js?v={self.js_v}" defer></script>
</body></html>
'''

    def cta(self, title=None, text=None):
        return f'''<section class="sec" id="kontakty"><div class="wrap"><div class="cta">
  <div><h2>{T(title or "Позвоните или напишите — ответим сразу")}</h2><p>{T(text or "Опишите задачу или пришлите фото в WhatsApp — назовём стоимость и время.")}</p></div>
  <div class="cta-b"><a class="btn btn-acc" href="tel:{PHONE}">{ic('phone')}{PHONE_FMT}</a><a class="btn btn-wa" href="{self.wa()}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a></div>
</div></div></section>'''

    def faq_html(self, items):
        return '<div class="faq">' + ''.join(f'<details><summary>{T(q)}{ic("chev")}</summary><div class="a">{T(a)}</div></details>' for q, a in items) + '</div>'

    def faq_ld(self, items):
        return {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}

    def crumbs(self, items):
        ol = ''.join(f'<li><a href="{u}">{E(n)}</a></li>' if u else f'<li>{E(n)}</li>' for n, u in items)
        return f'<div class="crumbs"><a href="/" class="back" data-back>{ic("left")}Назад</a><ol>{ol}</ol></div>'

    def bc_ld(self, items):
        return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': self.url + (u or '')} for i, (n, u) in enumerate(items)]}

    def write(self, rel, s):
        p = os.path.join(self.out, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, 'w', encoding='utf-8').write(s)

    def calc_html(self):
        if self.key != 'perevozki':
            return ''
        opts = ''.join(f'<option value="{DENSITY[s["slug"]]}">{E(s["name"])}</option>' for s in self.c['services'] if s['slug'] in DENSITY)
        return f'''<section class="sec" id="kalkulyator"><div class="wrap">
  <h2 class="sec-h">Калькулятор объёма</h2><p class="sec-d">{T("Площадь умножаем на толщину слоя и получаем кубы, а по насыпной плотности материала — примерный вес в тоннах.")}</p>
  <div class="calc" id="calc">
    <label>Материал<select id="cm">{opts}</select></label>
    <label>Площадь, м²<input id="ca" type="number" inputmode="decimal" min="0" step="any" value="50" /></label>
    <label>Толщина слоя, см<input id="ch" type="number" inputmode="decimal" min="0" step="any" value="10" /></label>
    <label>Запас на уплотнение, %<input id="cz" type="number" inputmode="decimal" min="0" step="any" value="15" /></label>
    <div class="calc-out" id="co">5,8 м³ ≈ 8,6 т</div>
    <p class="calc-note">{T("Расчёт ориентировочный: насыпная плотность зависит от влажности и фракции. Точный объём и стоимость подскажем по телефону или в WhatsApp.")}</p>
  </div>
</div></section>'''

    # ----- главная
    def home(self):
        c = self.c
        ld = {'@context': 'https://schema.org', '@graph': [self.org(),
              {'@type': 'WebSite', '@id': self.url + '/#site', 'url': self.url + '/', 'name': c['brand'], 'inLanguage': 'ru', 'publisher': {'@id': self.url + '/#org'}},
              self.faq_ld(c['faq'])]}
        pick = ''.join(f'<a href="{self.surl(s)}">{E(s["name"])}<span>{ic("right")}</span></a>' for s in c['services'][:6])
        cards = ''.join(f'<a class="card" href="{self.surl(s)}"><h3>{T(s["name"])}</h3><p>{T(s["short"])}</p><span class="more">Подробнее{ic("right")}</span></a>' for s in c['services'])
        if len(c['services']) % 3:
            pass
        steps = {
            'santexnik': [('Опишите задачу', 'Позвоните или пришлите фото в WhatsApp: что случилось и где.'), ('Согласуем цену и время', 'Назовём стоимость до начала работ и время приезда мастера.'), ('Мастер приезжает и делает', 'Сантехник выполняет работу, проверяет результат и убирает за собой.')],
            'elektrik': [('Опишите задачу', 'Позвоните или пришлите фото в WhatsApp: что не работает и где.'), ('Согласуем цену и время', 'Назовём стоимость до начала работ и время приезда электрика.'), ('Электрик приезжает и делает', 'Мастер находит причину, выполняет работу и проверяет, что всё работает безопасно.')],
            'perevozki': [('Назовите материал и объём', 'Песок, щебень, отсев, грунт: сколько тонн, кубов или машин нужно.'), ('Согласуем цену и время', 'Назовём стоимость с доставкой и время, когда самосвал будет у вас.'), ('Привозим и выгружаем', 'Самосвал доставляет материал и выгружает в указанном месте.')],
        }[self.key]
        st = ''.join(f'<div class="step"><h3>{T(a)}</h3><p>{T(b)}</p></div>' for a, b in steps)
        dist = ''.join(f'<a href="{self.durl(d)}">{d[1]} район</a>' for d in DISTRICTS)
        arts = ''.join(f'<a href="{self.aurl(a)}"><b>{T(a["title"])}</b><span>{T(a["desc"])}</span></a>' for a in c['articles'])
        body = self.head(c['title'], c['desc'], '/', ld) + self.header() + f'''
<main>
<section class="hero"><div class="wrap hero-g">
  <div>
    <h1 class="h1">{T(c['h1'])}</h1>
    <p class="lead">{T(c['lead'])}</p>
    <div class="hero-cta"><a class="btn btn-acc" href="tel:{PHONE}">{ic('phone')}Позвонить</a><a class="btn btn-ghost" href="{self.wa()}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a></div>
    <a class="hero-tel" href="tel:{PHONE}">{PHONE_FMT}</a>
  </div>
  <nav class="hero-pick" aria-label="{SEC_NAME[self.key]}">{pick}</nav>
</div></section>
<section class="sec" id="{self.sec}"><div class="wrap">
  <h2 class="sec-h">{ {'santexnik':'Сантехнические работы','elektrik':'Электромонтажные работы','perevozki':'Сыпучие материалы с доставкой'}[self.key] }</h2>
  <p class="sec-d">{T(c['about'])}</p>
  <div class="grid">{cards}</div>
</div></section>
{self.calc_html()}
<section class="sec sec-alt"><div class="wrap">
  <h2 class="sec-h">Как мы работаем</h2>
  <div class="steps" style="margin-top:28px">{st}</div>
</div></section>
<section class="sec" id="rayony"><div class="wrap">
  <h2 class="sec-h">{T(c['short'] + ' во всех районах Алматы')}</h2>
  <p class="sec-d">{T('Выезжаем во все районы города. Выберите свой, чтобы узнать подробности.')}</p>
  <div class="dist">{dist}</div>
</div></section>
<section class="sec sec-alt" id="voprosy"><div class="wrap">
  <h2 class="sec-h">Частые вопросы</h2>
  <div style="margin-top:28px">{self.faq_html(c['faq'])}</div>
</div></section>
<section class="sec" id="stati"><div class="wrap">
  <h2 class="sec-h">Полезные статьи</h2>
  <div class="arts" style="margin-top:28px">{arts}</div>
</div></section>
{self.cta()}
</main>
''' + self.footer()
        self.write('index.html', body)

    # ----- услуга
    def service(self, s):
        c = self.c
        u = self.surl(s)
        crumbs = [('Главная', '/'), (SEC_NAME[self.key], f'/#{self.sec}'), (s['name'], None)]
        ld = {'@context': 'https://schema.org', '@graph': [self.org(),
              {'@type': 'Service', 'name': s['h'], 'description': s['intro'], 'url': self.url + u, 'provider': {'@id': self.url + '/#org'}, 'areaServed': {'@type': 'City', 'name': 'Алматы'}},
              self.bc_ld([(n, x or u) for n, x in crumbs]), self.faq_ld(s['faq'])]}
        title = f'{s["h"]} — {c["brand"]}'
        desc = f'{s["h"]}: {lc(s["short"])}. {s["intro"].split(". ")[0].rstrip(".")}. Звоните: {PHONE_FMT}.'
        rows = ''.join(f'<li>{T(w)}</li>' for w in s['works'])
        rel = ''.join(f'<a href="{self.surl(o)}">{E(o["name"])}</a>' for o in c['services'] if o['slug'] != s['slug'])
        dist = ''.join(f'<a href="{self.durl(d)}">{d[1]} район</a>' for d in DISTRICTS)
        wa = self.wa(f'Здравствуйте! Интересует: {lc(s["name"])}.')
        body = self.head(title, desc, u, ld) + self.header() + f'''
<main class="page"><div class="wrap">
  {self.crumbs(crumbs)}
  <div class="pg">
    <article>
      <h1>{T(s['h'])}</h1>
      <p class="lead">{T(s['intro'])}</p>
      <h2>{'Что входит' if self.key != 'perevozki' else 'Что привозим'}</h2>
      <ul class="rows">{rows}</ul>
      <h2>Вопросы и ответы</h2>
      {self.faq_html(s['faq'])}
      <h2 style="margin-top:40px">{'Другие услуги' if self.key != 'perevozki' else 'Другие материалы'}</h2>
      <div class="rel">{rel}</div>
      <h2 style="margin-top:40px">Районы выезда</h2>
      <div class="rel">{dist}</div>
    </article>
    <aside class="side">
      <h3>{T(s['name'])}</h3>
      <p>{T('Опишите задачу или пришлите фото — назовём стоимость и время.')}</p>
      <a class="btn btn-acc" href="tel:{PHONE}">{ic('phone')}Позвонить</a>
      <a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a>
      <a class="side-tel" href="tel:{PHONE}">{PHONE_FMT}</a>
    </aside>
  </div>
</div></main>
''' + self.footer()
        self.write(u.strip('/') + '/index.html', body)

    # ----- район
    def district(self, d):
        c = self.c
        u = self.durl(d)
        crumbs = [('Главная', '/'), ('Районы', '/#rayony'), (f'{d[1]} район', None)]
        h1 = {'santexnik': f'Сантехник в {d[2]} районе Алматы', 'elektrik': f'Электрик в {d[2]} районе Алматы', 'perevozki': f'Сыпучие материалы с доставкой в {d[2]} районе Алматы'}[self.key]
        intro = {
            'santexnik': f'Вызов сантехника в {d[2]} районе: засоры, протечки, установка сантехники, бойлеров и счётчиков, замена труб. Опишите задачу по телефону или в WhatsApp — назовём стоимость и время приезда.',
            'elektrik': f'Вызов электрика в {d[2]} районе: розетки и выключатели, люстры, замена проводки, электрощиты и автоматы, поиск неисправностей. Опишите задачу по телефону или в WhatsApp — назовём стоимость и время приезда.',
            'perevozki': f'Доставка сыпучих материалов в {d[2]} районе: песок, щебень, отсев, ПГС, гравий, керамзит, чернозём и грунт. Назовите материал, объём и адрес — рассчитаем стоимость с доставкой.',
        }[self.key]
        faq = [(f'Выезжаете в {d[1]} район?' if self.key != 'perevozki' else f'Доставляете в {d[1]} район?',
                ('Да, ' + ('мастер выезжает' if self.key != 'perevozki' else 'доставляем материалы') + f' по всему {d[1]} району Алматы. Время ' + ('приезда' if self.key != 'perevozki' else 'доставки') + ' скажем при звонке.')),
               ('Как узнать стоимость?', 'Позвоните или напишите в WhatsApp +7 701 503 10 54: опишите задачу или пришлите фото, назовём цену заранее.')]
        ld = {'@context': 'https://schema.org', '@graph': [self.org(), self.bc_ld([(n, x or u) for n, x in crumbs]), self.faq_ld(faq)]}
        cards = ''.join(f'<a class="card" href="{self.surl(s)}"><h3>{T(s["name"])}</h3><p>{T(s["short"])}</p><span class="more">Подробнее{ic("right")}</span></a>' for s in c['services'])
        others = ''.join(f'<a href="{self.durl(o)}">{o[1]} район</a>' for o in DISTRICTS if o[0] != d[0])
        body = self.head(f'{h1} — {c["brand"]}', intro[:155], u, ld) + self.header() + f'''
<main class="page"><div class="wrap">
  {self.crumbs(crumbs)}
  <h1 class="h1" style="font-size:clamp(30px,4vw,48px)">{T(h1)}</h1>
  <p class="lead">{T(intro)}</p>
  <div class="hero-cta" style="margin-bottom:48px"><a class="btn btn-acc" href="tel:{PHONE}">{ic('phone')}{PHONE_FMT}</a><a class="btn btn-wa" href="{self.wa()}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a></div>
  <h2 class="sec-h" style="font-size:clamp(22px,2.4vw,30px);margin-bottom:20px">{SEC_NAME[self.key]} в {d[2]} районе</h2>
  <div class="grid" style="margin-bottom:48px">{cards}</div>
  <h2 class="sec-h" style="font-size:clamp(22px,2.4vw,30px);margin-bottom:20px">Вопросы и ответы</h2>
  {self.faq_html(faq)}
  <h2 class="sec-h" style="font-size:clamp(22px,2.4vw,30px);margin:48px 0 20px">Другие районы Алматы</h2>
  <div class="rel">{others}</div>
</div></main>
''' + self.footer()
        self.write(u.strip('/') + '/index.html', body)

    # ----- статья
    def article(self, a):
        c = self.c
        u = self.aurl(a)
        crumbs = [('Главная', '/'), ('Статьи', '/#stati'), (a['title'], None)]
        ld = {'@context': 'https://schema.org', '@graph': [self.org(), self.bc_ld([(n, x or u) for n, x in crumbs]),
              {'@type': 'Article', 'headline': a['title'], 'description': a['desc'], 'url': self.url + u, 'inLanguage': 'ru', 'datePublished': TODAY, 'dateModified': TODAY,
               'author': {'@id': self.url + '/#org'}, 'publisher': {'@id': self.url + '/#org'}, 'image': self.url + '/og.png'}]}
        secs = ''.join(f'<h2>{T(h)}</h2><p>{T(p)}</p>' for h, p in a['body'])
        rel = ''.join(f'<a href="{self.surl(s)}">{E(s["name"])}</a>' for s in c['services'][:6])
        body = self.head(f'{a["title"]} — {c["brand"]}', a['desc'], u, ld) + self.header() + f'''
<main class="page"><div class="wrap">
  {self.crumbs(crumbs)}
  <div class="pg">
    <article class="prose">
      <h1>{T(a['title'])}</h1>
      <p class="lead">{T(a['desc'])}</p>
      {secs}
      <h2>{'Услуги' if self.key != 'perevozki' else 'Материалы'}</h2>
      <div class="rel">{rel}</div>
    </article>
    <aside class="side">
      <h3>{T('Нужна помощь?')}</h3>
      <p>{T('Позвоните или напишите в WhatsApp — подскажем и назовём стоимость.')}</p>
      <a class="btn btn-acc" href="tel:{PHONE}">{ic('phone')}Позвонить</a>
      <a class="btn btn-wa" href="{self.wa()}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a>
      <a class="side-tel" href="tel:{PHONE}">{PHONE_FMT}</a>
    </aside>
  </div>
</div></main>
''' + self.footer()
        self.write(u.strip('/') + '/index.html', body)

    def not_found(self):
        body = self.head(f'Страница не найдена — {self.c["brand"]}', self.c['desc'], '/404', {'@context': 'https://schema.org', '@graph': [self.org()]}).replace('index, follow', 'noindex') + self.header() + f'''
<main class="page"><div class="wrap" style="padding:60px 24px 80px">
  <h1 class="h1" style="font-size:clamp(30px,4vw,48px)">Страница не найдена</h1>
  <p class="lead">{T('Возможно, ссылка устарела. Перейдите на главную или позвоните нам.')}</p>
  <div class="hero-cta"><a class="btn btn-acc" href="/">На главную</a><a class="btn btn-ghost" href="tel:{PHONE}">{ic('phone')}{PHONE_FMT}</a></div>
</div></main>
''' + self.footer()
        self.write('404.html', body)

    # ----- служебное
    def meta(self):
        c = self.c
        urls = ['/'] + [self.surl(s) for s in c['services']] + [self.durl(d) for d in DISTRICTS] + [self.aurl(a) for a in c['articles']]
        sm = ''.join(f'<url><loc>{self.url}{u}</loc><lastmod>{TODAY}</lastmod><priority>{"1.0" if u == "/" else "0.8" if self.sec in u else "0.6"}</priority></url>\n' for u in urls)
        self.write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
        bots = ['Googlebot', 'Bingbot', 'YandexBot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'meta-externalagent']
        self.write('robots.txt', ''.join(f'User-agent: {b}\nAllow: /\nDisallow: /api/\n\n' for b in bots) + f'User-agent: *\nAllow: /\nDisallow: /api/\n\nSitemap: {self.url}/sitemap.xml\n')
        L = [f'# {c["brand"]} — {lc(c["h1"])}', '', f'> {c["about"]}', '',
             '## Контакты', f'- Телефон и WhatsApp: {PHONE_FMT} (https://wa.me/{WA})', f'- Город: Алматы, выезд во все районы: ' + ', '.join(d[1] for d in DISTRICTS), f'- Сайт: {self.url}/', '',
             f'## {SEC_NAME[self.key]}']
        L += [f'- [{s["h"]}]({self.surl(s, True)}): {s["short"]}. {s["intro"]}' for s in c['services']]
        L += ['', '## Частые вопросы'] + [f'- {q} {a}' for q, a in c['faq']]
        L += ['', '## Статьи'] + [f'- [{a["title"]}]({self.aurl(a, True)}): {a["desc"]}' for a in c['articles']]
        L += ['', '## Другие услуги Aleke в Алматы'] + [f'- {SITES[k]["h1"]}: https://{SITES[k]["domain"]}/' for k in SITES if k != self.key] + ['- Все направления Aleke: https://aleke.kz/']
        self.write('llms.txt', '\n'.join(L) + '\n')
        man = dict(name=c['brand'], short_name=c['short'], start_url='/', scope='/', display='standalone', background_color=THEMES[self.key]['color'], theme_color=THEMES[self.key]['color'], lang='ru',
                   icons=[dict(src='/icon-192.png', sizes='192x192', type='image/png'), dict(src='/icon-512.png', sizes='512x512', type='image/png'), dict(src='/icon-512.png', sizes='512x512', type='image/png', purpose='maskable')])
        self.write('manifest.webmanifest', json.dumps(man, ensure_ascii=False, indent=1))
        vj = {'$schema': 'https://openapi.vercel.sh/vercel.json', 'trailingSlash': True, 'cleanUrls': True,
              'headers': [{'source': '/fonts/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                          {'source': '/(site.css|site.js|chat.js)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                          {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'}]}]}
        self.write('vercel.json', json.dumps(vj, indent=2))
        self.write('package.json', json.dumps({'name': 'aleke-' + self.key, 'private': True, 'type': 'module'}, indent=2))
        # база знаний для консультанта
        kb = dict(key=self.key, brand=c['brand'], url=self.url, phone=PHONE_FMT, wa=WA, about=c['about'], who=c['who'], whom=c['whom'],
                  services=[dict(slug=s['slug'], name=s['name'], short=s['short'], intro=s['intro'], works=s['works'], url=self.surl(s), keys=KEYS[self.key].get(s['slug'], ''),
                                 faq=s['faq'], density=DENSITY.get(s['slug'])) for s in c['services']],
                  faq=c['faq'], districts=[[d[1], d[2]] for d in DISTRICTS],
                  other=[dict(key=k, name=SITES[k]['h1'], url=f'https://{SITES[k]["domain"]}/') for k in SITES if k != self.key])
        self.write('api/_kb.js', '// Сгенерировано _build/build.py\nexport const KB = ' + json.dumps(kb, ensure_ascii=False, indent=1) + ';\n')

    def assets(self):
        css = BASE_CSS + self.t['css']
        self.write('site.css', css)
        for f in ('site.js', 'chat.js'):
            shutil.copy(os.path.join(B, 'assets', f), os.path.join(self.out, f))
        for f in ('_bot.js', 'chat.js'):
            shutil.copy(os.path.join(B, 'api', f), os.path.join(self.out, 'api', f))
        fd = os.path.join(self.out, 'fonts'); os.makedirs(fd, exist_ok=True)
        for fam, fid, ws in self.t['fonts']:
            for w in ws:
                for sub in ('cyrillic', 'latin'):
                    shutil.copy(os.path.join(B, 'fonts', f'{fid}-{sub}-{w}-normal.woff2'), fd)
        self.css_v = hashlib.md5(css.encode()).hexdigest()[:8]
        self.js_v = hashlib.md5(open(os.path.join(B, 'assets', 'site.js'), 'rb').read() + open(os.path.join(B, 'assets', 'chat.js'), 'rb').read()).hexdigest()[:8]

    def build(self):
        if os.path.isdir(self.out):
            for x in os.listdir(self.out):
                if x not in ('og.png', 'icon-192.png', 'icon-512.png', 'favicon.svg'):
                    p = os.path.join(self.out, x)
                    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
        os.makedirs(os.path.join(self.out, 'api'), exist_ok=True)
        self.meta()
        self.assets()
        self.home()
        for s in self.c['services']:
            self.service(s)
        for d in DISTRICTS:
            self.district(d)
        for a in self.c['articles']:
            self.article(a)
        self.not_found()
        n = sum(1 for _ in os.popen(f'find {self.out} -name index.html'))
        print(self.key, n, 'pages')


if __name__ == '__main__':
    for k in SITES:
        Site(k).build()
