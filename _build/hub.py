# Главная aleke.kz — «Мастера в Алматы» в стиле поддоменов (образец manipuliyator-almaty.kz)
import os, json, re, shutil
from urllib.parse import quote
from build import ROOT, B, TODAY, E, T, SPRITE, ic
from content import SITES, PHONE, PHONE_FMT, WA, DISTRICTS
from niche import NICHE
import style
import og

OUT = os.path.join(ROOT, 'main')
URL = 'https://aleke.kz'
DESC = 'Aleke — сантехник, электрик и доставка сыпучих материалов в Алматы. Один номер для ремонта в квартире, доме и на стройке: +7 701 503 10 54.'
TITLE = 'Мастера в Алматы — сантехник, электрик, сыпучие материалы | Aleke'
COL = dict(acc='#E3101D', acc2='#C00B16', ink='#FFFFFF', text='#E3101D', tint='#FDE4E4', soft='#F5F5F6', em_dark='#0B0B0C', em_cta='#FF4651')
VER = '2'

DIRS = [('santexnik', 'Сантехник в Алматы', 'Засоры, поиск скрытых утечек, замена труб и стояков, отопление, газовые котлы и водомеры.'),
        ('elektrik', 'Электрик в Алматы', 'Розетки, люстры, замена проводки, электрощиты и автоматы, поиск неисправностей.'),
        ('perevozki', 'Сыпучие материалы в Алматы', 'Песок, щебень, отсев, ПГС, гравий, керамзит, чернозём и грунт с доставкой самосвалом.')]

FAQ = [('Чем занимается Aleke?', 'Aleke — услуги для дома и стройки в Алматы: сантехнические и электромонтажные работы, а также доставка сыпучих материалов. У каждого направления свой сайт, телефон общий.'),
       ('Как вызвать мастера?', 'Позвоните или напишите в WhatsApp +7 701 503 10 54: опишите задачу и район. Скажем, когда мастер сможет приехать, и назовём стоимость до начала работ.'),
       ('В каких районах Алматы вы работаете?', 'Во всех районах: Алатауский, Алмалинский, Ауэзовский, Бостандыкский, Жетысуский, Медеуский, Наурызбайский и Турксибский.'),
       ('Можно заказать сразу несколько услуг?', 'Да. Например, сантехника и электрика при ремонте или материалы для стройки — расскажите о задаче целиком, согласуем всё по одному номеру.')]

STEPS = [('Заявка', 'Звоните или пишите в WhatsApp: что нужно сделать или привезти и куда.'), ('Расчёт', 'Называем стоимость до начала работ и время приезда.'),
         ('Приезд', 'Мастер или самосвал приезжает в согласованное время.'), ('Работа', 'Делаем и проверяем результат, материал выгружаем на месте.')]


def wa(t='Здравствуйте! Нужна помощь мастера.'):
    return f'https://wa.me/{WA}?text={quote(t)}'


def btn_wa(label='Написать в WhatsApp', cls='btn btn-wa'):
    return f'<a class="{cls}" href="{E(wa())}" target="_blank" rel="noopener">{ic("wa")}{label}</a>'


def btn_tel(cls='btn btn-line', label=None):
    return f'<a class="{cls}" href="tel:{PHONE}">{ic("ph")}{label or PHONE_FMT}</a>'


OGV = '1'
LW, LH = 0, 0


def head(path, title, desc, extra='', noindex=False):
    return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{'noindex' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1'}">
<link rel="canonical" href="{URL}{path}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="Aleke">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{URL}{path}"><meta property="og:image" content="{URL}/og.png?v={OGV}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="preload" href="/fonts/montserrat-cyrillic-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/site.css?v={VER}">
{extra}
</head>
<body>
<a class="skip" href="#main">К содержанию</a>
{SPRITE}
<header class="hd"><div class="wrap">
<a class="logo hub-logo" href="/" aria-label="Aleke, на главную"><img src="/logo.webp" width="{LW}" height="{LH}" alt="Aleke"><span>Мастера для дома и стройки</span></a>
<nav class="nav" aria-label="Направления">{''.join(f'<a href="https://{SITES[k]["domain"]}/">{E(h.replace(" в Алматы", ""))}</a>' for k, h, _ in DIRS)}</nav>
<a class="hd-ph" href="tel:{PHONE}">{PHONE_FMT}</a>
{btn_wa('WhatsApp', 'btn btn-dark')}
<button class="burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="mnav"><span></span></button>
</div></header>
<nav class="mnav" id="mnav" aria-label="Меню"><a href="/">Главная</a>{''.join(f'<a href="https://{SITES[k]["domain"]}/">{E(h)}</a>' for k, h, _ in DIRS)}{btn_tel()}{btn_wa()}</nav>
'''


def foot():
    links = ''.join(f'<li><a href="https://{SITES[k]["domain"]}/">{E(h)}</a></li>' for k, h, _ in DIRS)
    return f'''<footer class="ft"><div class="wrap">
<div class="ft-g">
 <div class="ft-brand"><img src="/logo-white.webp" width="{LW}" height="{LH}" alt="Aleke" loading="lazy"><p>{T('Сантехник, электрик и сыпучие материалы с доставкой. Один номер для всех задач.')}</p></div>
 <div><h4>Направления</h4><ul>{links}</ul></div>
 <div><h4>Районы</h4><ul>{''.join(f'<li>{E(d[1])} район</li>' for d in DISTRICTS[:6])}</ul></div>
 <div><h4>Связь</h4><a class="ft-ph" href="tel:{PHONE}">{PHONE_FMT}</a><ul><li><a href="{E(wa())}" target="_blank" rel="noopener">WhatsApp</a></li></ul></div>
</div>
<div class="ft-b"><span>© 2026 Aleke, Алматы</span><span>Разработка и продвижение сайта <a href="https://www.anuken.kz/" target="_blank" rel="noopener">Anuken</a></span></div>
</div></footer>
<div class="fnav" data-up="/"><div class="nb"><button class="f-back" type="button" aria-label="Назад">{ic('back')}</button><button class="f-up" type="button" aria-label="Наверх">{ic('up')}</button></div></div>
<div class="mbar">{btn_tel('btn btn-line', 'Позвонить')}{btn_wa('WhatsApp')}</div>
<script>window.AL={{"wa":"{WA}"}};</script>
<script src="/site.js?v={VER}" defer></script>
</body></html>
'''


def tile_img(k):
    d = os.path.join(ROOT, k, 'img')
    if not os.path.exists(os.path.join(d, 'hero-800.webp')):
        return ''
    os.makedirs(os.path.join(OUT, 'img'), exist_ok=True)
    for wd in (800, 1600):
        shutil.copy(os.path.join(d, f'hero-{wd}.webp'), os.path.join(OUT, 'img', f'{k}-{wd}.webp'))
    c = style.city(NICHE[k]['color'])
    return (f'<div class="im">{c}<img src="/img/{k}-800.webp" srcset="/img/{k}-800.webp 800w, /img/{k}-1600.webp 1600w" '
            f'sizes="(max-width:600px) 100vw, 33vw" alt="{E(SITES[k]["h1"])}" loading="lazy" decoding="async"></div>')


def home():
    cards = ''
    for k, h, p in DIRS:
        im = tile_img(k)
        cl = NICHE[k]['color']
        cards += (f'<a class="svc-c{"" if im else " noim"}" href="https://{SITES[k]["domain"]}/" style="--acc:{cl["acc"]};--acc2:{cl["acc2"]};--acci:{cl["ink"]}">'
                  f'{im}<div class="tx"><h3>{E(h)}</h3><p>{T(p)}</p><span class="more">Перейти на сайт</span></div></a>')
    pick = ''.join(f'<a href="https://{SITES[k]["domain"]}/">{E(h)}</a>' for k, h, _ in DIRS)
    faq = ''.join(f'<details><summary>{T(q)}</summary><p>{T(a)}</p></details>' for q, a in FAQ)
    facts = [('3', 'направления по одному номеру'), ('8', 'районов Алматы, работаем во всех'), ('₸', 'цену называем до начала работ')]
    body = f'''<section class="hero"><div class="wrap hg"><div>
<h1>Мастера<br><em class="wave">в Алматы</em><br>для дома и&nbsp;стройки</h1>
<p class="hero-p">{T('Сантехник, электрик и доставка сыпучих материалов. Один номер для ремонта в квартире, доме и на стройке — выезжаем по всем районам Алматы.')}</p>
<div class="hero-a">{btn_wa('Написать в WhatsApp', 'btn btn-acc')}<a class="hero-ph" href="tel:{PHONE}">{PHONE_FMT}</a></div></div>
<div class="pick"><h2>Выберите направление</h2><div class="links">{pick}</div></div></div>
<div class="wrap facts">{"".join(f"<div class=fact><b>{E(a)}</b><span>{T(b)}</span></div>" for a, b in facts)}</div></section>
<section class="sec"><div class="wrap"><div class="sec-h"><div><h2><em>Направления</em> Aleke</h2></div><p>{T('У каждого направления свой сайт с услугами, ответами на вопросы и консультантом.')}</p></div>
<div class="svc hub3">{cards}</div></div></section>
<section class="sec steps" style="padding-top:0"><div class="wrap"><div class="sec-h"><div><h2><em>От звонка</em> до готовой работы</h2></div></div>
<div class="grid4">{"".join(f'<div class="card"><h3>{E(t)}</h3><p>{T(d)}</p></div>' for t, d in STEPS)}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-h"><div><h2><em>Работаем</em> во всех районах Алматы</h2></div><p>{T('Выезжаем в квартиры, частные дома, офисы и на стройки по всему городу.')}</p></div>
<div class="tags">{"".join(f"<span>{E(d[1])} район</span>" for d in DISTRICTS)}</div></div></section>
<section class="sec"><div class="wrap faq-wrap"><div><h2><em>Частые</em> вопросы</h2><div style="margin-top:24px">{btn_wa('Задать вопрос')}</div></div><div class="faq">{faq}</div></div></section>
<section class="cta"><div class="wrap"><div><h2>Позвоните или напишите, <em>подскажем мастера</em></h2><p>{T('Ответим сразу и скажем, кто из мастеров нужен для вашей задачи.')}</p></div>
<div class="act">{btn_tel('btn btn-dark')}{btn_wa('WhatsApp')}</div></div></section>'''
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Organization', '@id': URL + '/#org', 'name': 'Aleke', 'url': URL + '/', 'telephone': PHONE, 'logo': URL + '/icon-512.png',
         'areaServed': {'@type': 'City', 'name': 'Алматы'},
         'contactPoint': {'@type': 'ContactPoint', 'telephone': PHONE, 'contactType': 'customer service', 'availableLanguage': ['ru', 'kk']},
         'subOrganization': [{'@type': t, 'name': SITES[k]['brand'], 'url': f'https://{SITES[k]["domain"]}/'} for (k, _, _), t in zip(DIRS, ['Plumber', 'Electrician', 'HomeAndConstructionBusiness'])]},
        {'@type': 'WebSite', '@id': URL + '/#site', 'name': 'Aleke', 'url': URL + '/', 'inLanguage': 'ru', 'publisher': {'@id': URL + '/#org'}},
        {'@type': 'ItemList', 'name': 'Направления Aleke', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': h, 'url': f'https://{SITES[k]["domain"]}/'} for i, (k, h, _) in enumerate(DIRS)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]}]}
    return head('/', TITLE, DESC, f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>') + f'<main id="main">{body}</main>' + foot()


def w(path, s, mode='w'):
    p = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if 'b' not in mode and path.endswith('.html'):
        s = re.sub(r'\n\s*\n+', '\n', s)
    with open(p, mode, encoding=None if 'b' in mode else 'utf-8') as f:
        f.write(s)


def build():
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(os.path.join(OUT, 'fonts'))
    global LW, LH
    LW, LH = og.logo_files(OUT, os.path.join(B, 'brand', 'hub-logo'))
    og.banner(os.path.join(OUT, 'og.png'), os.path.join(B, 'brand', 'hub-logo.png'), '', 'Мастера', 'в Алматы', 'Сантехник, электрик, сыпучие материалы', COL)
    og.icons_from(OUT, os.path.join(B, 'brand', 'icon-aleke.png'))
    global OGV
    import hashlib
    OGV = hashlib.md5(open(os.path.join(OUT, 'og.png'), 'rb').read()).hexdigest()[:8]
    for f in ('montserrat-cyrillic-800-normal', 'montserrat-latin-800-normal', 'golos-text-cyrillic-400-normal', 'golos-text-latin-400-normal',
              'golos-text-cyrillic-600-normal', 'golos-text-latin-600-normal'):
        shutil.copy(os.path.join(B, 'fonts', f + '.woff2'), os.path.join(OUT, 'fonts'))
    css = re.sub(r'\n\s*', '\n', style.css(COL, 'hub')).strip() + '\n.hub-logo img{height:46px}.ft-brand img{height:52px}@media(max-width:860px){.hub-logo img{height:38px}}\n.hub3{grid-template-columns:repeat(3,1fr)}@media(max-width:1180px){.hub3{grid-template-columns:1fr}}'
    w('site.css', css)
    shutil.copy(os.path.join(B, 'assets', 'site.js'), os.path.join(OUT, 'site.js'))
    w('index.html', home())
    nf = f'<main id="main"><section class="nf"><div class="wrap"><h1>Страница не найдена</h1><p>{T("Возможно, ссылка устарела. Перейдите на главную или выберите направление.")}</p><div class="hero-a" style="justify-content:center">{btn_wa()}<a class="btn btn-ghost" href="/">На главную</a></div></div></section></main>'
    w('404.html', head('/404', 'Страница не найдена | Aleke', DESC, noindex=True) + nf + foot())
    bots = ['Googlebot', 'Bingbot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'PerplexityBot', 'Perplexity-User', 'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'meta-externalagent']
    w('robots.txt', ''.join(f'User-agent: {b}\nAllow: /\nDisallow: /api/\nDisallow: /stats/\n\n' for b in bots) + f'User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /stats/\n\nSitemap: {URL}/sitemap.xml\n')
    w('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n<url><loc>{URL}/</loc><lastmod>{TODAY}</lastmod><priority>1.0</priority></url>\n</urlset>\n')
    L = ['# Aleke — мастера в Алматы', '', f'> {DESC}', '', '## Контакты', f'- Телефон и WhatsApp: {PHONE_FMT} (https://wa.me/{WA})',
         '- Город: Алматы, все районы: ' + ', '.join(d[1] for d in DISTRICTS), '', '## Направления']
    L += [f'- [{h}](https://{SITES[k]["domain"]}/): {p} Подробно: https://{SITES[k]["domain"]}/llms.txt' for k, h, p in DIRS]
    L += ['', '## Частые вопросы'] + [f'- {q} {a}' for q, a in FAQ]
    w('llms.txt', '\n'.join(L) + '\n')
    w('manifest.webmanifest', json.dumps({'name': 'Aleke — мастера в Алматы', 'short_name': 'Aleke', 'id': '/', 'start_url': '/', 'scope': '/', 'display': 'standalone',
                                          'background_color': '#ffffff', 'theme_color': '#ffffff',
                                          'icons': [{'src': '/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': '/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]}, ensure_ascii=False))
    w('vercel.json', json.dumps({'trailingSlash': True,
                                 'redirects': [{'source': '/:path*', 'has': [{'type': 'host', 'value': 'www.aleke.kz'}], 'destination': 'https://aleke.kz/:path*', 'permanent': True}],
                                 'headers': [{'source': '/stats/(.*)', 'headers': [{'key': 'X-Robots-Tag', 'value': 'noindex, nofollow'}, {'key': 'Cache-Control', 'value': 'no-cache'}]},
                                             {'source': '/(fonts|img)/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                                             {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'}]}]}, indent=1))
    import stats_gen
    stats_gen.install(OUT, 'main')
    print('main ok')


if __name__ == '__main__':
    build()
