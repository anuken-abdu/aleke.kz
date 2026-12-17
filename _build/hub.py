# Главная aleke.kz — «Мастера в Алматы»: хаб для трёх направлений (сантехник, электрик, сыпучие материалы)
import os, json, shutil
from build import ROOT, B, TODAY, E, T, typo, lc, SPRITE, ic, SECTION
from content import SITES, PHONE, PHONE_FMT, WA, DISTRICTS
from urllib.parse import quote

OUT = os.path.join(ROOT, 'main')
URL = 'https://aleke.kz'
DESC = 'Aleke — сантехник, электрик и доставка сыпучих материалов в Алматы. Один номер для ремонта в квартире, доме и на стройке: +7 701 503 10 54.'
TITLE = 'Мастера в Алматы — сантехник, электрик, сыпучие материалы | Aleke'
VER = '1'

DIRS = [
    dict(key='santexnik', name='Сантехник', h='Сантехник в Алматы', lead='Засоры, протечки, установка сантехники, бойлеров и счётчиков, замена труб и отопление.',
         bg='#0A6FB5', ink='#FFFFFF', sub='#D6E8F6', btn='#FFFFFF', btnink='#0A6FB5', line='rgba(255,255,255,.22)'),
    dict(key='elektrik', name='Электрик', h='Электрик в Алматы', lead='Розетки, люстры, замена проводки, электрощиты и автоматы, поиск неисправностей.',
         bg='#111315', ink='#F4F5F6', sub='#B9BEC4', btn='#FFD21F', btnink='#111315', line='rgba(255,255,255,.14)'),
    dict(key='perevozki', name='Сыпучие материалы', h='Сыпучие материалы в Алматы', lead='Песок, щебень, отсев, ПГС, гравий, керамзит, чернозём и грунт с доставкой самосвалом.',
         bg='#C4561E', ink='#FFFFFF', sub='#F6DCCB', btn='#2A211B', btnink='#FBF8F3', line='rgba(255,255,255,.24)'),
]

FAQ = [
    ('Чем занимается Aleke?', 'Aleke — услуги для дома и стройки в Алматы: сантехнические и электромонтажные работы, а также доставка сыпучих материалов. У каждого направления свой сайт, телефон общий.'),
    ('Как вызвать мастера?', 'Позвоните или напишите в WhatsApp +7 701 503 10 54: опишите задачу и район. Скажем, когда мастер сможет приехать, и назовём стоимость до начала работ.'),
    ('В каких районах Алматы вы работаете?', 'Во всех районах: Алатауский, Алмалинский, Ауэзовский, Бостандыкский, Жетысуский, Медеуский, Наурызбайский и Турксибский.'),
    ('Можно заказать сразу несколько услуг?', 'Да. Например, сантехника и электрика при ремонте или материалы для стройки — расскажите о задаче целиком, согласуем всё по одному номеру.'),
]

FONTS = [('Onest', 'onest', [800]), ('Golos Text', 'golos-text', [400, 600])]
RNG = (('cyrillic', 'U+0301,U+0400-045F,U+0490-0491,U+04B0-04B1,U+2116'), ('latin', 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'))

CSS = r'''
:root{--bg:#F4F2EE;--bg2:#FFFFFF;--ink:#15181C;--ink2:#4A5058;--mute:#80868E;--line:#E2DED6;--acc:#15181C;--wa:#1FA855;--r:18px}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font-family:'Golos Text',system-ui,sans-serif;font-size:16px;line-height:1.6;color:var(--ink);background:var(--bg);-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
.ic{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;flex:none}
h1,h2,h3{font-family:'Onest','Golos Text',sans-serif;font-weight:800;letter-spacing:-.025em;line-height:1.1;text-wrap:balance}
p,li,.a{text-wrap:pretty}
.wrap{width:100%;max-width:1240px;margin:0 auto;padding:0 24px}
@media(min-width:1600px){.wrap{max-width:1440px}}
@media(min-width:2200px){.wrap{max-width:1680px}}
.top{position:sticky;top:0;z-index:50;background:rgba(244,242,238,.92);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
.top .wrap{display:flex;align-items:center;justify-content:space-between;gap:20px;height:68px}
.logo{font-family:'Onest',sans-serif;font-weight:800;font-size:24px;letter-spacing:-.03em}
.top nav{display:flex;gap:28px;font-weight:600;font-size:15px;color:var(--ink2)}
.top nav a:hover{color:var(--ink)}
.top-tel{font-weight:600;font-size:16px;white-space:nowrap}
.hero{padding:80px 0 56px}
.hero h1{font-size:clamp(40px,6.4vw,92px);max-width:14ch}
.hero p{font-size:clamp(17px,1.5vw,20px);color:var(--ink2);max-width:640px;margin-top:22px}
.cta{display:flex;flex-wrap:wrap;gap:12px;margin-top:32px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;height:56px;padding:0 26px;border-radius:14px;font-weight:600;font-size:16px;transition:transform .15s,opacity .2s}
.btn:hover{transform:translateY(-1px)}
.btn-ink{background:var(--ink);color:#fff}
.btn-wa{background:var(--wa);color:#fff}
.dirs{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;padding-bottom:96px}
.dir{display:flex;flex-direction:column;border-radius:var(--r);padding:34px 32px 30px;min-height:100%;position:relative;overflow:hidden}
.dir h2{font-size:clamp(26px,2.3vw,34px)}
.dir h2 a::after{content:'';position:absolute;inset:0}
.dir>p{margin-top:12px;font-size:16px}
.dir ul{list-style:none;margin:26px 0 30px;position:relative;z-index:1}
.dir li a{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:12px 0;border-top:1px solid var(--dl);font-weight:600;font-size:15px}
.dir li:last-child a{border-bottom:1px solid var(--dl)}
.dir li a .ic{width:16px;height:16px;opacity:.6;transition:transform .2s,opacity .2s}
.dir li a:hover .ic{opacity:1;transform:translateX(3px)}
.dir .go{margin-top:auto;align-self:flex-start;display:inline-flex;align-items:center;gap:10px;height:50px;padding:0 22px;border-radius:12px;font-weight:600;font-size:15px;position:relative;z-index:1}
.dir .go .ic{width:18px;height:18px}
.sec{padding:88px 0;border-top:1px solid var(--line)}
.sec h2{font-size:clamp(30px,3.4vw,48px);margin-bottom:14px}
.sec-d{color:var(--ink2);max-width:720px;margin-bottom:40px;text-wrap:balance}
.how{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));border-top:1px solid var(--line)}
.how div{padding:28px 32px 8px 0}
.how div+div{padding-left:32px;border-left:1px solid var(--line)}
.how h3{font-size:20px;letter-spacing:-.015em;margin-bottom:8px}
.how p{color:var(--ink2);font-size:15px}
.areas{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.areas span{background:var(--bg2);border:1px solid var(--line);border-radius:12px;padding:16px 18px;font-weight:600;font-size:15px}
.faq{display:grid;gap:10px;max-width:900px}
.faq details{background:var(--bg2);border:1px solid var(--line);border-radius:14px}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:20px 22px;font-weight:600;font-size:16.5px;text-wrap:balance}
.faq summary::-webkit-details-marker{display:none}
.faq summary .ic{transition:transform .2s}
.faq details[open] summary .ic{transform:rotate(180deg)}
.faq .a{padding:0 22px 20px;color:var(--ink2);max-width:820px;text-wrap:balance}
.end{background:var(--ink);color:#F4F5F6;border-radius:var(--r);padding:56px;display:grid;grid-template-columns:1fr auto;gap:32px;align-items:center;margin:0 0 88px}
.end h2{font-size:clamp(28px,3vw,42px)}
.end p{color:#B9BEC4;margin-top:10px}
.end .btn-ink{background:#F4F5F6;color:var(--ink)}
.foot{border-top:1px solid var(--line);padding:40px 0 48px;font-size:14px;color:var(--ink2)}
.foot .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px 40px}
.foot nav{display:flex;flex-wrap:wrap;gap:10px 24px;font-weight:600;color:var(--ink)}
.floats{position:fixed;right:20px;bottom:22px;z-index:60;display:flex;flex-direction:column;gap:12px;align-items:flex-end}
.fl{width:52px;height:52px;border-radius:50%;display:grid;place-items:center;border:0;cursor:pointer;box-shadow:0 8px 24px rgba(0,0,0,.18)}
.fl .ic{width:22px;height:22px}
.fl-up{background:var(--bg2);color:var(--ink);opacity:0;pointer-events:none;transition:opacity .2s}
.fl-up.on{opacity:1;pointer-events:auto}
.fl-wa{background:var(--wa);color:#fff}
.nf{padding:120px 0;min-height:60vh}
.nf h1{font-size:clamp(36px,5vw,64px)}
.nf p{color:var(--ink2);margin-top:16px}
@media(max-width:1100px){
  .dirs{grid-template-columns:1fr}
  .dir{padding:30px 26px 28px}
  .areas{grid-template-columns:repeat(2,minmax(0,1fr))}
}
@media(max-width:768px){
  .wrap{padding:0 16px}
  .top nav{display:none}
  .hero{padding:44px 0 36px}
  .cta .btn{flex:1 1 100%}
  .sec{padding:60px 0}
  .how{grid-template-columns:1fr}
  .how div,.how div+div{padding:22px 0 14px;border-left:0}
  .how div+div{border-top:1px solid var(--line)}
  .end{grid-template-columns:1fr;padding:34px 24px;margin-bottom:60px}
  .end .cta{margin-top:0}
  .areas{display:flex;flex-wrap:wrap;gap:8px}
  .areas span{padding:12px 16px;font-size:14.5px}
  .floats{right:14px;bottom:16px}
  .foot{padding-bottom:100px}
}
'''

JS = '''(function(){var u=document.getElementById('up');if(!u)return;addEventListener('scroll',function(){u.classList.toggle('on',scrollY>600)},{passive:true});u.addEventListener('click',function(){scrollTo({top:0,behavior:'smooth'})});})();'''


def wa(text='Здравствуйте! Нужна помощь мастера.'):
    return f'https://wa.me/{WA}?text={quote(text)}'


def head(title, desc, path, ld):
    fonts = ''.join(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(/fonts/{fid}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}"
                    for fam, fid, ws in FONTS for w in ws for sub, rng in RNG)
    return f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}" />
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1" />
<link rel="canonical" href="{URL}{path}" />
<meta name="theme-color" content="#15181C" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="apple-touch-icon" href="/icon-192.png" />
<link rel="manifest" href="/manifest.webmanifest" />
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Aleke" />
<meta property="og:title" content="{E(title)}" />
<meta property="og:description" content="{E(desc)}" />
<meta property="og:url" content="{URL}{path}" />
<meta property="og:image" content="{URL}/og.png" />
<meta property="og:locale" content="ru_RU" />
<meta name="twitter:card" content="summary_large_image" />
<link rel="preload" href="/fonts/onest-cyrillic-800-normal.woff2" as="font" type="font/woff2" crossorigin />
<style>{fonts}</style>
<link rel="stylesheet" href="/site.css?v={VER}" />
{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>' if ld else ''}
</head>
<body>
{SPRITE}
<header class="top"><div class="wrap">
  <a class="logo" href="/">Aleke</a>
  <nav aria-label="Направления">{''.join(f'<a href="https://{SITES[d["key"]]["domain"]}/">{E(d["name"])}</a>' for d in DIRS)}</nav>
  <a class="top-tel" href="tel:{PHONE}">{PHONE_FMT}</a>
</div></header>
'''


def foot():
    return f'''<footer class="foot"><div class="wrap">
  <div>© 2026 Aleke, Алматы <br /><a href="tel:{PHONE}">{PHONE_FMT}</a></div>
  <nav aria-label="Сайты Aleke">{''.join(f'<a href="https://{SITES[d["key"]]["domain"]}/">{E(d["h"])}</a>' for d in DIRS)}</nav>
  <div>Разработка сайта — <a href="https://www.anuken.kz/" style="font-weight:600;color:var(--ink)">Anuken</a></div>
</div></footer>
<div class="floats">
  <button class="fl fl-up" id="up" aria-label="Наверх">{ic('up')}</button>
  <a class="fl fl-wa" href="{wa()}" target="_blank" rel="noopener" aria-label="WhatsApp">{ic('wa')}</a>
</div>
<script>{JS}</script>
</body>
</html>
'''


def home():
    tiles = ''
    for d in DIRS:
        c = SITES[d['key']]
        base = f'https://{c["domain"]}'
        sec = SECTION[d['key']]
        lis = ''.join(f'<li><a href="{base}/{sec}/{s["slug"]}/">{E(s["name"])}{ic("right")}</a></li>' for s in c['services'][:5])
        tiles += f'''<article class="dir" style="background:{d['bg']};color:{d['ink']};--dl:{d['line']}">
  <h2><a href="{base}/">{E(d['h'])}</a></h2>
  <p style="color:{d['sub']}">{T(d['lead'])}</p>
  <ul>{lis}</ul>
  <a class="go" href="{base}/" style="background:{d['btn']};color:{d['btnink']}">Перейти на сайт{ic('right')}</a>
</article>'''
    faq = ''.join(f'<details><summary>{T(q)}{ic("chev")}</summary><div class="a">{T(a)}</div></details>' for q, a in FAQ)
    areas = ''.join(f'<span>{E(n)} район</span>' for _, n, _ in DISTRICTS)
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': URL + '/#org', 'name': 'Aleke', 'url': URL + '/', 'telephone': PHONE, 'logo': URL + '/icon-512.png',
         'areaServed': {'@type': 'City', 'name': 'Алматы'},
         'contactPoint': {'@type': 'ContactPoint', 'telephone': PHONE, 'contactType': 'customer service', 'availableLanguage': ['ru', 'kk']},
         'subOrganization': [{'@type': t, 'name': SITES[d['key']]['brand'], 'url': f'https://{SITES[d["key"]]["domain"]}/'} for d, t in zip(DIRS, ['Plumber', 'Electrician', 'HomeAndConstructionBusiness'])]},
        {'@type': 'WebSite', '@id': URL + '/#site', 'name': 'Aleke', 'url': URL + '/', 'inLanguage': 'ru', 'publisher': {'@id': URL + '/#org'}},
        {'@type': 'ItemList', 'name': 'Направления Aleke', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': d['h'], 'url': f'https://{SITES[d["key"]]["domain"]}/'} for i, d in enumerate(DIRS)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
    ]}
    return head(TITLE, DESC, '/', ld) + f'''<main>
<section class="hero"><div class="wrap">
  <h1>Мастера в&nbsp;Алматы</h1>
  <p>{T('Сантехник, электрик и доставка сыпучих материалов. Один номер для ремонта в квартире, доме и на стройке — выезжаем по всем районам Алматы.')}</p>
  <div class="cta"><a class="btn btn-ink" href="tel:{PHONE}">{ic('phone')}{PHONE_FMT}</a><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic('wa')}Написать в WhatsApp</a></div>
</div></section>
<section class="wrap dirs" aria-label="Направления">{tiles}</section>
<section class="sec"><div class="wrap">
  <h2>Как мы работаем</h2>
  <p class="sec-d">{T('Одинаково по всем направлениям: быстро договариваемся и называем цену до начала работ.')}</p>
  <div class="how">
    <div><h3>Опишите задачу</h3><p>{T('Позвоните или пришлите фото в WhatsApp: что нужно сделать или привезти и куда.')}</p></div>
    <div><h3>Согласуем цену и время</h3><p>{T('Назовём стоимость до начала работ и время, когда мастер или самосвал будет у вас.')}</p></div>
    <div><h3>Приезжаем и делаем</h3><p>{T('Мастер выполняет работу и проверяет результат, материалы выгружаем в указанном месте.')}</p></div>
  </div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>Работаем во всех районах Алматы</h2>
  <p class="sec-d">{T('Выезжаем в квартиры, частные дома, офисы и на стройки по всему городу.')}</p>
  <div class="areas">{areas}</div>
</div></section>
<section class="sec"><div class="wrap">
  <h2>Частые вопросы</h2>
  <div class="faq" style="margin-top:32px">{faq}</div>
</div></section>
<div class="wrap"><div class="end">
  <div><h2>Позвоните или напишите</h2><p>{T('Ответим сразу и подскажем, кто из мастеров нужен.')}</p></div>
  <div class="cta" style="margin-top:0"><a class="btn btn-ink" href="tel:{PHONE}">{ic('phone')}{PHONE_FMT}</a><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a></div>
</div></div>
</main>
''' + foot()


def not_found():
    return head('Страница не найдена | Aleke', DESC, '/404', None) + f'''<main class="wrap nf">
  <h1>Страница не найдена</h1>
  <p>{T('Возможно, адрес изменился. Перейдите на главную или выберите направление.')}</p>
  <div class="cta"><a class="btn btn-ink" href="/">На главную</a><a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ic('wa')}WhatsApp</a></div>
</main>
''' + foot()


def w(path, s, mode='w'):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, mode, encoding=None if 'b' in mode else 'utf-8') as f:
        f.write(s)


def build():
    keep = {f: open(os.path.join(OUT, f), 'rb').read() for f in ('og.png', 'icon-192.png', 'icon-512.png', 'favicon.svg') if os.path.exists(os.path.join(OUT, f))}
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, 'fonts'))
    for f, b in keep.items():
        w(f, b, 'wb')
    for fam, fid, ws in FONTS:
        for wt in ws:
            for sub, _ in RNG:
                n = f'{fid}-{sub}-{wt}-normal.woff2'
                shutil.copy(os.path.join(B, 'fonts', n), os.path.join(OUT, 'fonts', n))
    w('index.html', home())
    w('404.html', not_found())
    w('site.css', CSS.strip())
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'meta-externalagent']
    w('robots.txt', ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots) + f'User-agent: *\nAllow: /\n\nSitemap: {URL}/sitemap.xml\n')
    w('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>{URL}/</loc><lastmod>{TODAY}</lastmod><priority>1.0</priority></url>\n</urlset>\n')
    L = ['# Aleke — мастера в Алматы', '', f'> {DESC}', '', '## Контакты', f'- Телефон и WhatsApp: {PHONE_FMT} (https://wa.me/{WA})',
         '- Город: Алматы, все районы: ' + ', '.join(n for _, n, _ in DISTRICTS), '', '## Направления']
    for d in DIRS:
        c = SITES[d['key']]
        L.append(f'- [{d["h"]}](https://{c["domain"]}/): {d["lead"]} Подробно: https://{c["domain"]}/llms.txt')
    L += ['', '## Частые вопросы'] + [f'- {q} {a}' for q, a in FAQ]
    w('llms.txt', '\n'.join(L) + '\n')
    w('manifest.webmanifest', json.dumps({'name': 'Aleke — мастера в Алматы', 'short_name': 'Aleke', 'start_url': '/', 'scope': '/', 'display': 'standalone',
                                          'background_color': '#F4F2EE', 'theme_color': '#15181C',
                                          'icons': [{'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]}, ensure_ascii=False))
    w('vercel.json', json.dumps({'cleanUrls': False, 'trailingSlash': True,
                                 'redirects': [{'source': '/:path*', 'has': [{'type': 'host', 'value': 'www.aleke.kz'}], 'destination': 'https://aleke.kz/:path*', 'permanent': True}],
                                 'headers': [{'source': '/fonts/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                                             {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'}]}]}, indent=1))
    print('main ok')


if __name__ == '__main__':
    build()
