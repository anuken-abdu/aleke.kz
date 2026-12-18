# Стили сайтов Aleke — по образцу manipuliyator-almaty.kz, акцент под каждую нишу.
from urllib.parse import quote

FONTS = r'''@font-face{font-family:"Mont";font-weight:800;font-display:swap;src:url(/fonts/montserrat-cyrillic-800-normal.woff2) format("woff2");unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:"Mont";font-weight:800;font-display:swap;src:url(/fonts/montserrat-latin-800-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+20B8,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Golos";font-weight:400;font-display:swap;src:url(/fonts/golos-text-cyrillic-400-normal.woff2) format("woff2");unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:"Golos";font-weight:400;font-display:swap;src:url(/fonts/golos-text-latin-400-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+20B8,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:"Golos";font-weight:600;font-display:swap;src:url(/fonts/golos-text-cyrillic-600-normal.woff2) format("woff2");unicode-range:U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116}
@font-face{font-family:"Golos";font-weight:600;font-display:swap;src:url(/fonts/golos-text-latin-600-normal.woff2) format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+20B8,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
'''

CSS = r'''
:root{
  --ink:#0b0b0c;--paper:#fff;--soft:@SOFT@;--line:#e6e6e8;--line2:#d4d4d8;
  --tx:#0b0b0c;--mu:#5e6066;--acc:@ACC@;--acc2:@ACC2@;--acci:@INK@;--acct:@TEXT@;--tint:@TINT@;--wa:#1FA855;
  --fh:"Mont","Arial Black",Arial,sans-serif;--fb:"Golos",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  --r:14px;--rs:10px;--w:1520px;--px:clamp(16px,4vw,56px);--sy:clamp(56px,7vw,104px);
}
*,*::before,*::after{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth;scroll-padding-top:90px}
body{margin:0;background:var(--paper);color:var(--tx);font:400 17px/1.6 var(--fb);overflow-x:hidden}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
button,input,select,textarea{font:inherit;color:inherit}
button{background:none;border:0;padding:0;cursor:pointer}
h1,h2,h3{font-family:var(--fh);font-weight:800;line-height:1.08;letter-spacing:-.01em;margin:0;text-wrap:balance}
h1 em,h2 em,h3 em{font-style:normal;color:var(--acct)}
h2{font-size:clamp(28px,3.3vw,48px)}
h3{font-size:clamp(19px,1.5vw,22px);line-height:1.2}
p{margin:0;text-wrap:pretty}
.ic{width:20px;height:20px;flex:none;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}
.wrap{max-width:var(--w);margin:0 auto;padding:0 var(--px)}
.sec{padding:var(--sy) 0}
.sec-h{display:flex;align-items:end;justify-content:space-between;gap:24px;margin-bottom:clamp(28px,3.2vw,46px)}
.sec-h p{max-width:560px;color:var(--mu)}
@media(max-width:860px){.sec-h{flex-direction:column;align-items:flex-start;gap:14px}}
.wave{position:relative;display:inline-block;padding-bottom:.12em}
.wave::after{content:"";position:absolute;left:0;right:0;bottom:-.14em;height:.32em;background:url("data:image/svg+xml,@WAVE@") repeat-x left center/1.05em 100%}
.skip{position:absolute;left:-999px;top:8px;background:#fff;padding:8px 14px;z-index:99}.skip:focus{left:8px}

/* кнопки */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:54px;padding:0 28px;border-radius:8px;border:2px solid transparent;font:600 16px/1 var(--fb);text-decoration:none;cursor:pointer;transition:background .15s,border-color .15s,color .15s;white-space:nowrap}
.btn .ic{width:20px;height:20px}
.btn-acc{background:var(--acc);color:var(--acci)}.btn-acc:hover{background:var(--acc2)}
.btn-wa{background:var(--wa);color:#fff}.btn-wa:hover{background:#178a45}
.btn-dark{background:var(--ink);color:#fff}.btn-dark:hover{background:#2b2b2e}
.btn-line{border-color:var(--ink);background:#fff;color:var(--ink)}.btn-line:hover{background:var(--ink);color:#fff}
.btn-ghost{border-color:var(--line2);background:#fff}.btn-ghost:hover{border-color:var(--ink)}

/* шапка */
.hd{position:sticky;top:0;z-index:40;background:rgba(255,255,255,.97);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.hd .wrap{display:flex;align-items:center;gap:28px;height:80px}
.logo{display:flex;flex-direction:column;align-items:flex-start;flex:none;text-decoration:none;line-height:1}
.logo img{display:block;height:56px;width:auto}
.logo b{font:800 24px/1 var(--fh);letter-spacing:-.01em;color:var(--ink)}
.logo b em{font-style:normal;color:var(--acct)}
.logo span{margin-top:6px;font:600 12px/1.2 var(--fb);color:var(--mu)}
.nav{display:flex;gap:2px;margin-left:auto}
.nav a{padding:10px 13px;border-radius:8px;text-decoration:none;font-size:16px;color:var(--ink)}
.nav a:hover,.nav a[aria-current]{color:var(--acct)}
.hd-ph{font:800 18px/1 var(--fh);text-decoration:none;white-space:nowrap}
.hd-ph:hover{color:var(--acct)}
.hd .btn{min-height:48px;padding:0 22px}
.burger{display:none;margin-left:auto;width:48px;height:48px;border:0;border-radius:8px;background:var(--ink);cursor:pointer;align-items:center;justify-content:center}
.burger span,.burger span::before,.burger span::after{display:block;width:20px;height:2px;background:#fff;position:relative;content:""}
.burger span::before{position:absolute;top:-6px}.burger span::after{position:absolute;top:6px}
.mnav{display:none}
@media(max-width:1180px){.nav{display:none}.hd-ph{margin-left:auto}}
@media(max-width:860px){
  .hd .wrap{height:68px;gap:12px}.logo img{height:46px}.logo b{font-size:20px}.logo span{font-size:11px}.hd-ph,.hd .btn{display:none}.burger{display:inline-flex}
  .mnav{position:fixed;inset:68px 0 0;background:#fff;z-index:39;overflow:auto;padding:18px var(--px) 120px}
  .mnav.on{display:block}
  .mnav a{display:block;padding:15px 0;border-bottom:1px solid var(--line);text-decoration:none;font-weight:600;font-size:18px}
  .mnav .btn{display:flex;margin-top:14px;width:100%;border-bottom:0}
}

/* первый экран */
.hero{background:#fff;position:relative}
.hero .hg{display:grid;grid-template-columns:.95fr 1.05fr;gap:clamp(24px,4vw,64px);align-items:center;padding-top:clamp(28px,4vw,64px);padding-bottom:clamp(16px,2vw,28px)}
.hero h1{font-size:clamp(38px,4.5vw,72px);line-height:1.06}
.hero-p{margin-top:26px;font-size:clamp(17px,1.3vw,20px);color:var(--mu);max-width:580px}
.hero-a{display:flex;flex-wrap:wrap;align-items:center;gap:14px 22px;margin-top:32px}
.hero-ph{font:800 22px/1 var(--fh);color:var(--ink);text-decoration:none;white-space:nowrap}
.hero-ph:hover{color:var(--acct)}
.vis{position:relative;display:flex;align-items:flex-end;justify-content:center;min-height:200px}
.vis .city{position:absolute;left:0;right:0;bottom:6%;width:100%;height:auto}
.vis img{position:relative;z-index:1;width:100%;height:auto;filter:drop-shadow(0 18px 22px rgba(0,0,0,.18))}
.hero-img{border-radius:var(--r);overflow:hidden;aspect-ratio:4/3}.hero-img img{width:100%;height:100%;object-fit:cover}
.pick{background:var(--soft);border:1px solid var(--line);border-radius:var(--r);padding:clamp(22px,2.4vw,34px)}
.pick h2{font-size:clamp(22px,1.8vw,28px)}
.pick .links{margin-top:12px}
.pick .btn{width:100%;margin-top:20px}
.facts{display:grid;grid-template-columns:repeat(3,auto);justify-content:center;gap:24px clamp(32px,5vw,90px);padding-top:clamp(24px,3vw,40px);padding-bottom:clamp(8px,2vw,24px)}
.fact{display:flex;align-items:center;gap:14px}
.fact b{font:800 clamp(52px,5vw,76px)/1 var(--fh);color:var(--acct);letter-spacing:-.03em}
.fact span{font-size:17px;line-height:1.3;max-width:190px}
@media(max-width:980px){.hero .hg{grid-template-columns:1fr;text-align:center}.hero h1,.hero-p{margin-left:auto;margin-right:auto}.hero-a{justify-content:center}.vis,.pick{order:2;max-width:680px;margin:0 auto;width:100%;text-align:left}}
@media(max-width:720px){.facts{grid-template-columns:1fr;justify-content:start;gap:18px;max-width:340px}.fact b{font-size:44px;min-width:64px;text-align:center}.fact span{font-size:16px;max-width:none}.hero .pick{display:none}}
@media(max-width:520px){.hero-a .btn{flex:1 1 100%}}

/* внутренние страницы */
.crumbs{display:flex;flex-wrap:wrap;align-items:center;gap:6px 10px;font-size:14px;color:var(--mu);margin-bottom:20px}
.crumbs a{color:var(--mu);text-decoration:none}.crumbs a:hover{color:var(--acct)}
.crumbs span[aria-hidden]{color:var(--line2)}
.ph-hero{background:var(--soft);border-bottom:1px solid var(--line)}
.ph-hero .hg{grid-template-columns:1.1fr .9fr;padding-top:clamp(28px,3.6vw,56px);padding-bottom:clamp(32px,4vw,60px);text-align:left}
.ph-hero h1{font-size:clamp(32px,4vw,60px)}
.ph-hero.noimg .hg{grid-template-columns:1fr}
.ph-hero.noimg h1{max-width:1050px}
@media(max-width:980px){.ph-hero .hg{grid-template-columns:1fr;text-align:left}.ph-hero .hero-a{justify-content:flex-start}.ph-hero h1,.ph-hero .hero-p{margin-left:0}}

/* карточки услуг */
.svc{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.svc-c{display:flex;flex-direction:column;text-align:center;background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden;text-decoration:none;transition:border-color .15s,box-shadow .15s}
.svc-c:hover{border-color:var(--ink);box-shadow:0 18px 40px -24px rgba(0,0,0,.35)}
.svc-c .im{position:relative;aspect-ratio:16/10;display:flex;align-items:flex-end;justify-content:center;padding:14px 14px 6px;background:#fff}
.svc-c .im .city{position:absolute;left:0;right:0;bottom:0;width:100%;height:auto}
.svc-c .im img{position:absolute;z-index:1;left:12px;right:12px;top:12px;bottom:4px;width:calc(100% - 24px);height:calc(100% - 16px);object-fit:contain;object-position:center bottom}
.svc-c .im.ph{padding:0}.svc-c .im.ph img{object-fit:cover}
.svc-c .tx{display:flex;flex-direction:column;align-items:center;flex:1;padding:18px 22px 24px}
.svc-c.noim .tx{padding-top:28px}
.svc-c h3{font-size:20px}
.svc-c p{margin-top:10px;color:var(--mu);font-size:15px;flex:1}
.more{display:inline-flex;align-items:center;justify-content:center;margin-top:18px;min-height:46px;padding:0 22px;border-radius:8px;background:var(--acc);color:var(--acci);font-weight:600;font-size:15px}
.svc-c:hover .more{background:var(--acc2)}
.svc-x{background:var(--ink);border-color:var(--ink);color:#fff;justify-content:center;padding:30px 26px}
.svc-x:hover{border-color:var(--ink)}
.svc-x{grid-column:span var(--s4,1)}
.svc-x.w4{flex-direction:row;align-items:center;justify-content:space-between;gap:28px;text-align:left}
.svc-x.w4 .more{margin-top:0;flex:none}
.svc-x h3{font-size:clamp(24px,2vw,30px)}
.svc-x p{color:#c8c8cc;margin-top:14px;flex:none}
.svc-x .more{background:#fff;color:var(--ink);align-self:center;padding:0 28px}.svc-x:hover .more{background:#f0f0f0}
@media(max-width:1180px){.svc{grid-template-columns:repeat(2,1fr)}.svc-x{grid-column:span var(--s2,1)}.svc-x.w4:not(.w2){flex-direction:column;text-align:center;justify-content:center}.svc-x.w4:not(.w2) .more{margin-top:18px}}
@media(max-width:600px){.svc{grid-template-columns:1fr}.svc-x{grid-column:auto}.svc-x.w4{flex-direction:column;text-align:center}.svc-x.w4 .more{margin-top:18px}}

.svc-rest{margin-top:20px}
.svc-rest summary{display:none;list-style:none}
.svc-rest summary::-webkit-details-marker{display:none}
@media(max-width:600px){.svc-rest summary{display:flex;align-items:center;justify-content:center;gap:10px;min-height:54px;border:1.5px solid var(--line);border-radius:var(--rs);font-weight:600;cursor:pointer;background:#fff}
.svc-rest summary::after{content:"";width:8px;height:8px;border-right:2px solid var(--acct);border-bottom:2px solid var(--acct);transform:translateY(-2px) rotate(45deg);transition:transform .2s}
.svc-rest[open] summary::after{transform:translateY(2px) rotate(-135deg)}
.svc-rest[open] .dist{margin-top:10px}}
.svc-all{display:flex;justify-content:center;margin-top:clamp(24px,3vw,36px)}
.svc-all .btn{min-width:260px}
.faq-art{margin-top:clamp(28px,3vw,40px);padding-top:clamp(22px,2.4vw,30px);border-top:1px solid var(--line);display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.faq-art h3{font-size:18px;margin-bottom:2px}
.faq-art a{color:var(--tx);text-decoration:none;font-weight:600;line-height:1.35}
.faq-art a:hover{color:var(--acct)}
.faq-art a.all{color:var(--acct)}
@media(max-width:600px){
.cmp .svc{gap:10px}
.cmp .svc-c:not(.svc-x){display:grid;grid-template-columns:102px minmax(0,1fr);align-items:stretch;text-align:left}
.cmp .svc-c:not(.svc-x) .im{width:92px;height:auto;min-height:92px;aspect-ratio:auto;padding:0;margin:10px 0 10px 10px;background:var(--soft);border-radius:var(--rs)}
.cmp .svc-c:not(.svc-x) .im .city{display:none}
.cmp .svc-c:not(.svc-x) .im img{left:6px;right:6px;top:6px;bottom:6px;width:calc(100% - 12px);height:calc(100% - 12px);object-position:center}
.cmp .svc-c:not(.svc-x) .tx{min-width:0;justify-content:center}
.cmp .svc-c:not(.svc-x) .tx{align-items:flex-start;padding:16px 44px 16px 18px;position:relative}
.cmp .svc-c.noim:not(.svc-x) .tx{grid-column:1/-1;padding-top:16px}
.cmp .svc-c:not(.svc-x) h3{font-size:17px}
.cmp .svc-c:not(.svc-x) p{margin-top:4px;font-size:14px}
.cmp .svc-c:not(.svc-x) .more{display:none}
.cmp .svc-c:not(.svc-x) .tx::after{content:"→";position:absolute;right:18px;top:50%;transform:translateY(-50%);color:var(--acct);font-weight:600;font-size:18px}
.svc-all .btn{width:100%}}

/* заявка */
.order{background:var(--soft)}
.order .wrap{display:grid;grid-template-columns:.9fr 1.1fr;gap:clamp(28px,5vw,80px);align-items:start}
.order .lead{margin-top:18px;color:var(--mu);max-width:520px}
.order ul{list-style:none;padding:0;margin:28px 0 0;display:grid;gap:12px;max-width:520px}
.order li{padding:16px 18px;background:#fff;border:1px solid var(--line);border-radius:var(--rs);color:var(--mu);font-size:15px}
.order li b{display:block;color:var(--ink);font-size:16px;margin-bottom:2px}
.order li a{color:var(--acct);font-weight:600;text-decoration:none}
.form{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:clamp(22px,2.6vw,36px);box-shadow:0 24px 60px -40px rgba(0,0,0,.35)}
.form h3{font-size:24px}
.fl{display:block;margin-top:20px;font-weight:600;font-size:14px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px}
.chip{position:relative}
.chip input{position:absolute;opacity:0;inset:0}
.chip span{display:inline-flex;align-items:center;min-height:42px;padding:0 15px;border:1.5px solid var(--line2);border-radius:8px;font-size:15px;cursor:pointer;background:#fff;transition:border-color .12s,background .12s,color .12s}
.chip input:checked+span{background:var(--acc);border-color:var(--acc);color:var(--acci)}
.chip input:focus-visible+span{outline:2px solid var(--ink);outline-offset:2px}
.fi{width:100%;margin-top:8px;min-height:50px;padding:12px 14px;border:1.5px solid var(--line2);border-radius:8px;background:#fff;font-size:16px}
.fi:focus{outline:0;border-color:var(--ink)}
.frow{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.form .btn{width:100%;margin-top:24px;min-height:58px;font-size:17px}
.fnote{margin-top:12px;font-size:13px;color:var(--mu);text-align:center}
@media(max-width:980px){.order .wrap{grid-template-columns:1fr}}
@media(max-width:520px){.frow{grid-template-columns:1fr;gap:0}}

/* карточки */
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.card{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:clamp(22px,2vw,30px)}
.card h3{position:relative;padding-top:22px}
.card h3::before{content:"";position:absolute;left:0;top:0;width:44px;height:5px;border-radius:3px;background:var(--acc)}
.card p{margin-top:12px;color:var(--mu);font-size:16px}
.steps .card{background:var(--soft);border-color:var(--soft)}
@media(max-width:1100px){.grid4{grid-template-columns:repeat(2,1fr)}}
@media(max-width:900px){.grid3{grid-template-columns:repeat(2,1fr)}}
@media(max-width:600px){.grid3{grid-template-columns:1fr}.grid4{gap:10px}.grid4>.card{min-width:0;padding:18px 14px}.grid4 .card h3{font-size:17px;padding-top:18px}.grid4 .card p{font-size:14px;margin-top:8px}
.order ul li:not(:last-child){display:none}.order ul{margin-top:20px}
.sec .dist a{min-height:54px}}

/* теги */
.tags{display:flex;flex-wrap:wrap;gap:10px}
.tags span,.tags a{display:inline-flex;align-items:center;min-height:46px;padding:0 20px;border-radius:8px;background:#fff;border:1.5px solid var(--line2);font-weight:600;font-size:16px;text-decoration:none}
.tags a:hover{border-color:var(--ink)}

/* акцентный баннер */
.dark{background:var(--acc);color:var(--acci)}
.dark .muted{color:var(--acci);opacity:.86}
.dark h2 em{color:@EMDARK@}
.mg{display:grid;grid-template-columns:1fr 1.1fr;gap:clamp(28px,4vw,72px);align-items:center}
.mg p.muted{margin-top:18px;max-width:640px}
.mg .btn{margin-top:30px;background:#fff;color:var(--ink)}.mg .btn:hover{background:#f0f0f0}
.todo{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.todo li{padding:20px 22px;border-radius:var(--rs);background:rgba(255,255,255,.14);border:1.5px solid rgba(255,255,255,.35);font-weight:600;font-size:17px}
@ELEKTRIK_TODO@
.calc{display:grid;grid-template-columns:1fr 1fr;gap:14px;background:#fff;color:var(--ink);border-radius:var(--r);padding:clamp(22px,2.4vw,32px)}
.calc label{display:flex;flex-direction:column;gap:8px;min-width:0;font-weight:600;font-size:14px}
.calc input,.calc select{width:100%;min-width:0;min-height:50px;padding:0 14px;border:1.5px solid var(--line2);border-radius:8px;background:#fff;font-size:16px}
.calc input:focus,.calc select:focus{outline:0;border-color:var(--ink)}
.calc-out{grid-column:1/-1;display:flex;align-items:center;justify-content:center;min-height:64px;border-radius:8px;background:var(--ink);color:#fff;font:800 24px/1 var(--fh)}
.calc-note{grid-column:1/-1;font-size:13px;color:var(--mu)}
@media(max-width:980px){.mg{grid-template-columns:1fr}}
@media(max-width:520px){.calc{grid-template-columns:1fr}}

/* районы */
.dist{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.dist a{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:64px;padding:0 20px;background:#fff;border:1.5px solid var(--line);border-radius:var(--rs);text-decoration:none;font-weight:600}
.dist a::after{content:"→";color:var(--acct);font-weight:600}
.dist a:hover{border-color:var(--ink)}
.subs{margin-top:22px;color:var(--mu)}
.subs b{color:var(--tx)}
@media(max-width:1100px){.dist{grid-template-columns:repeat(2,1fr)}}
@media(max-width:520px){.dist{grid-template-columns:1fr}}

/* вопросы */
.faq{display:grid;gap:10px}
.faq details{background:#fff;border:1.5px solid var(--line);border-radius:var(--rs)}
.faq details[open]{border-color:var(--ink)}
.faq summary{display:flex;justify-content:space-between;gap:20px;align-items:center;padding:20px 24px;cursor:pointer;font-weight:600;font-size:18px;list-style:none}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";flex:none;width:34px;height:34px;border-radius:50%;background:var(--acc);color:var(--acci);display:grid;place-items:center;font-weight:400;font-size:22px;line-height:1;transition:transform .15s}
.faq details[open] summary::after{transform:rotate(45deg);background:var(--ink);color:#fff}
.faq details p{padding:0 24px 22px;color:var(--mu)}
.faq-wrap{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(28px,4vw,72px)}
@media(max-width:980px){.faq-wrap{grid-template-columns:1fr}}

/* статьи */
.art{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.art a{display:flex;flex-direction:column;background:#fff;border:1.5px solid var(--line);border-radius:var(--r);padding:26px;text-decoration:none;min-height:230px}
.art a:hover{border-color:var(--ink)}
.art h3{font-size:21px}
.art p{margin-top:12px;color:var(--mu);font-size:15px;flex:1}
.art .more{align-self:flex-start}
@media(max-width:980px){.art{grid-template-columns:1fr 1fr}}
@media(max-width:600px){.art{grid-template-columns:1fr}.art a{min-height:0}}

/* призыв */
.cta{background:var(--ink);color:#fff}
.cta .wrap{display:flex;align-items:center;justify-content:space-between;gap:28px;padding-top:clamp(44px,5vw,72px);padding-bottom:clamp(44px,5vw,72px)}
.cta h2{max-width:780px}
.cta h2 em{color:@EMCTA@}
.cta p{margin-top:12px;color:#c8c8cc;max-width:640px}
.cta .act{display:flex;flex-wrap:wrap;gap:12px;flex:none}
.cta .btn-dark{background:#fff;color:var(--ink)}.cta .btn-dark:hover{background:#f0f0f0}
@media(max-width:980px){.cta .wrap{flex-direction:column;align-items:flex-start}}
@media(max-width:520px){.cta .act{width:100%}.cta .act .btn{flex:1 1 100%}}

/* текстовые страницы */
.doc{display:grid;grid-template-columns:minmax(0,1fr) 380px;gap:clamp(28px,4vw,72px);align-items:start}
.prose{max-width:820px}
.prose h2{font-size:clamp(24px,2.2vw,32px);margin:44px 0 16px}
.prose h2:first-child{margin-top:0}
.prose p{margin:0 0 16px;font-size:18px;line-height:1.7}
.prose ul{margin:0 0 16px;padding-left:0;list-style:none}
.prose li{padding:10px 0;border-bottom:1px solid var(--line)}
.prose a{color:var(--acct)}
.aside{position:sticky;top:104px;display:grid;gap:14px}
.box{background:#fff;border:1.5px solid var(--line);border-radius:var(--r);padding:26px}
.box h3{font-size:22px}
.box p{margin-top:10px;color:var(--mu);font-size:15px}
.box .btn{width:100%;margin-top:14px}
.box-acc{background:var(--acc);border-color:var(--acc);color:var(--acci)}
.box-acc p{color:var(--acci);opacity:.86}
.box-acc .big{display:block;margin-top:14px;font:800 28px/1 var(--fh);color:var(--acci);text-decoration:none}
.links a{display:flex;justify-content:space-between;padding:13px 0;border-bottom:1px solid var(--line);text-decoration:none;font-weight:600;font-size:15px}
.links a:last-child{border-bottom:0}
.links a:hover{color:var(--acct)}
.links a::after{content:"→";color:var(--acct)}
@media(max-width:1060px){.doc{grid-template-columns:1fr}.aside{position:static}}

/* подвал */
.ft{background:var(--ink);color:#b6b6bb;padding:clamp(48px,5vw,80px) 0 calc(32px + env(safe-area-inset-bottom))}
.ft-g{display:grid;grid-template-columns:1.3fr 1fr 1fr 1.1fr;gap:36px}
.ft h4{margin:0 0 16px;font:800 15px/1 var(--fh);color:#fff}
.ft a{text-decoration:none;color:#b6b6bb}.ft a:hover{color:#fff}
.ft ul{list-style:none;padding:0;margin:0;display:grid;gap:10px;font-size:15px}
.ft-brand img{display:block;height:64px;width:auto}
.ft-brand b{display:block;font:800 24px/1.1 var(--fh);color:#fff}
.ft-brand b em{font-style:normal;color:@EMCTA@}
.ft-brand p{margin-top:14px;font-size:15px;max-width:340px}
.ft-ph{display:block;font:800 24px/1 var(--fh);color:#fff!important;margin-bottom:12px}
.ft-b{display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px;margin-top:48px;padding-top:24px;border-top:1px solid #26262a;font-size:14px}
.ft-b a{color:#fff}
@media(max-width:1000px){.ft-g{grid-template-columns:1fr 1fr}}
@media(max-width:560px){.ft-g{grid-template-columns:1fr 1fr;gap:30px 20px}.ft-g>div:first-child,.ft-g>div:last-child{grid-column:1/-1}.ft ul{font-size:14px}}

/* назад, наверх, консультант, нижняя панель */
.fnav{position:fixed;right:18px;bottom:22px;z-index:35;display:flex;flex-direction:column;align-items:flex-end;gap:10px}
.fnav .nb{display:flex;flex-direction:column;gap:10px;opacity:0;pointer-events:none;transition:opacity .2s}
.fnav.on .nb{opacity:1;pointer-events:auto}
.fnav .nb button{width:52px;height:52px;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;box-shadow:0 10px 24px -10px rgba(0,0,0,.5)}
.fnav .nb button:hover{background:var(--acc);color:var(--acci)}
.fnav .nb .ic{width:24px;height:24px}
.f-ai{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 22px 0 18px;border-radius:50px;background:var(--acc);color:var(--acci);font-weight:600;font-size:15px;box-shadow:0 12px 28px -12px rgba(0,0,0,.45)}
.f-ai:hover{background:var(--acc2)}
.f-ai .ic{width:22px;height:22px}
.mbar{display:none}
@media(max-width:860px){
  body{padding-bottom:calc(74px + env(safe-area-inset-bottom))}
  .mbar{display:grid;grid-template-columns:1fr 1fr;gap:8px;position:fixed;left:0;right:0;bottom:0;z-index:36;padding:9px 10px calc(9px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid var(--line)}
  .mbar .btn{min-height:52px;padding:0 10px}
  .mbar .btn-line{border-color:var(--ink)}
  .fnav{bottom:calc(86px + env(safe-area-inset-bottom));right:12px}
  .fnav .nb button{width:48px;height:48px}
  .f-ai{width:52px;height:52px;padding:0;justify-content:center}
  .f-ai span{display:none}
}
.nf{text-align:center;padding:clamp(80px,12vw,160px) 0}
.nf h1{font-size:clamp(36px,5vw,70px)}
.nf p{margin:18px auto 28px;color:var(--mu);max-width:520px}

/* консультант */
.chat{position:fixed;right:20px;bottom:22px;z-index:90;width:400px;height:min(640px,calc(100dvh - 44px));display:none;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 24px 70px rgba(0,0,0,.28);overflow:hidden;color:var(--ink)}
.chat.on{display:flex}
.chat-h{display:flex;align-items:center;gap:12px;padding:14px 12px 14px 18px;border-bottom:1px solid var(--line)}
.chat-h div{flex:1;min-width:0}
.chat-h b{display:block;font:800 16px/1.2 var(--fh)}
.chat-h span{display:block;margin-top:3px;font-size:12px;color:var(--mu)}
.chat-x{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;color:var(--ink)}
.chat-x:hover{background:var(--soft)}
.chat-b{flex:1;overflow-y:auto;overscroll-behavior:contain;padding:16px;display:flex;flex-direction:column;gap:10px;background:var(--soft)}
.msg{max-width:86%;padding:11px 14px;border-radius:14px;font-size:15px;line-height:1.55;white-space:pre-wrap;word-wrap:break-word}
.msg.bot{align-self:flex-start;background:#fff;border:1px solid var(--line);border-bottom-left-radius:4px}
.msg.me{align-self:flex-end;background:var(--acc);color:var(--acci);border-bottom-right-radius:4px}
.msg a{color:var(--acct);text-decoration:underline}
.msg.me a{color:inherit}
.msg-wa{align-self:flex-start;display:inline-flex;align-items:center;gap:9px;background:var(--wa);color:#fff;padding:12px 18px;border-radius:10px;font-size:15px;font-weight:600;text-decoration:none}
.msg-wa .ic{width:20px;height:20px}
.sv{align-self:stretch;border:1px solid var(--line);border-radius:12px;background:#fff;padding:14px 16px}
.sv b{display:block;font:800 16px/1.25 var(--fh);margin-bottom:6px}
.sv p{font-size:14px;color:var(--mu);margin-bottom:12px}
.sv div{display:flex;gap:8px}
.sv a{flex:1;min-height:42px;display:flex;align-items:center;justify-content:center;gap:7px;border-radius:8px;font-size:14px;font-weight:600;white-space:nowrap;text-decoration:none}
.sv .m{border:1.5px solid var(--line2)}
.sv .m:hover{border-color:var(--ink)}
.sv .w{background:var(--wa);color:#fff}
.sv .w .ic{width:18px;height:18px}
.chat .chips{flex-wrap:nowrap;overflow-x:auto;margin:0;padding:10px 16px;scrollbar-width:none;background:var(--soft)}
.chat .chips::-webkit-scrollbar{display:none}
.chat .chip{flex:0 0 auto;padding:9px 15px;border:1.5px solid var(--line2);border-radius:8px;font-size:14px;font-weight:600;background:#fff}
.chat .chip:hover{border-color:var(--ink)}
.chat-f{display:flex;gap:8px;align-items:flex-end;padding:10px 12px;border-top:1px solid var(--line)}
.chat-f textarea{flex:1;resize:none;max-height:120px;min-height:46px;padding:12px 14px;background:#fff;border:1.5px solid var(--line2);border-radius:10px;font-size:16px;line-height:1.4;outline:none}
.chat-f textarea:focus{border-color:var(--ink)}
.chat-s{width:46px;height:46px;flex-shrink:0;border-radius:10px;display:flex;align-items:center;justify-content:center;background:var(--acc);color:var(--acci)}
.chat-s:disabled{opacity:.45}
.chat-m{display:flex;justify-content:space-between;gap:10px;padding:0 14px 10px;font-size:12px;color:var(--mu)}
.chat-m button{color:var(--acct);font-size:12px;font-weight:600;white-space:nowrap}
body.lock{overflow:hidden}
@media(max-width:600px){.chat{inset:0;width:auto;height:100dvh;border-radius:0;border:0}}
'''


def css(c, key):
    wave = quote(f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 40 12'><path d='M0 6 Q5 1 10 6 T20 6 T30 6 T40 6' fill='none' stroke='{c['text']}' stroke-width='3' stroke-linecap='round'/></svg>", safe="/:=' ")
    out = CSS
    todo = ''
    if c['ink'] != '#FFFFFF':  # светлый акцент (электрик): тёмный текст на жёлтом
        todo = '.todo li{background:rgba(17,19,21,.07);border-color:rgba(17,19,21,.22)}.dark .mg .btn{background:var(--ink);color:#fff}.dark .mg .btn:hover{background:#2b2b2e}'
    for k, v in {'@SOFT@': c['soft'], '@ACC@': c['acc'], '@ACC2@': c['acc2'], '@INK@': c['ink'], '@TEXT@': c['text'], '@TINT@': c['tint'],
                 '@WAVE@': wave, '@EMDARK@': c['em_dark'], '@EMCTA@': c.get('em_cta', c['acc']),
                 '@ELEKTRIK_TODO@': todo}.items():
        out = out.replace(k, v)
    return FONTS + out


def city(c):
    """Силуэт города за фото техники/мастера (как на образце), в цветах ниши."""
    a, t = c['acc'], c['tint']
    return (f'<svg class="city" viewBox="0 0 800 300" preserveAspectRatio="xMidYMax meet" aria-hidden="true" xmlns="http://www.w3.org/2000/svg">'
            f'<path d="M0 230 L70 170 L120 195 L190 110 L250 160 L300 125 L360 175 L430 95 L500 150 L560 115 L630 170 L700 130 L800 190 L800 300 L0 300Z" fill="{t}"/>'
            f'<path d="M430 95 L452 118 L440 116 L462 140 L445 136 L470 160 L430 140 L392 160 L416 136 L400 140 L420 116 L408 118Z" fill="#fff"/>'
            f'<g fill="{a}"><path d="M20 300V214h22v-14h18v14h14v86z"/><path d="M80 300V180h30v120z"/><path d="M84 186h6v8h-6zM98 186h6v8h-6zM84 202h6v8h-6zM98 202h6v8h-6zM84 218h6v8h-6zM98 218h6v8h-6z" fill="#fff"/>'
            f'<path d="M116 300V236h26v64z"/><path d="M148 300V150l3-60h4l3 60v150z"/><circle cx="153" cy="108" r="9"/>'
            f'<path d="M650 300V226h24v74z"/><path d="M680 300V168l20-18 20 18v132z"/><path d="M690 178h6v8h-6zM704 178h6v8h-6zM690 194h6v8h-6zM704 194h6v8h-6zM690 210h6v8h-6zM704 210h6v8h-6z" fill="#fff"/>'
            f'<path d="M726 300V200h30v100z"/><path d="M762 300V240h26v60z"/></g></svg>')
