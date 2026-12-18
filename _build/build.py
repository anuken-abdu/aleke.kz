# -*- coding: utf-8 -*-
"""Сборка трёх сайтов Aleke (santexnik, elektrik, perevozki) в папки репозитория.
Дизайн по образцу manipuliyator-almaty.kz. Запуск: python3 _build/build.py
Фото: положить PNG (на прозрачном фоне) или JPG в _build/photos/<сайт>/<имя>.png — см. README."""
import os, re, json, html, shutil, hashlib
from urllib.parse import quote
from content import SITES, PHONE, PHONE_FMT, WA, DISTRICTS
from niche import NICHE, SUBURBS
import style
import og

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, '_build')
TODAY = '2026-12-18'
E = html.escape
NB = '\u00a0'
_short = re.compile(r'(?<![\w-])([А-Яа-яЁё]{1,2})\s+(?=\S)')


def typo(s):
    if not isinstance(s, str):
        return s
    s = _short.sub(lambda m: m.group(1) + NB, s)
    s = re.sub(r'(\d)-(\d)', '\\1\u2011\\2', s)
    s = s.replace(PHONE_FMT, PHONE_FMT.replace(' ', NB))
    if s.count(' ') >= 3:
        m = re.search(r'([^ \u00a0]+) ([^ ]{1,16})$', s)
        if m and len(m.group(1)) + len(m.group(2)) <= 22:  # длинную пару не склеиваем: в узкой колонке она не помещается
            s = s[:m.start(2) - 1] + NB + m.group(2)
    return s.replace(' —', NB + '—')


def lc(s):
    return s[:1].lower() + s[1:] if s[:2] != s[:2].upper() else s


def T(s):
    return E(typo(s))


# Иконки. WhatsApp — фирменный залитый знак, остальные — контурные.
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-wa" viewBox="0 0 24 24"><path fill="currentColor" stroke="none" d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.9-4.45 9.9-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2Zm0 18.15h-.01a8.23 8.23 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.23 8.25-8.23 2.2 0 4.27.86 5.83 2.42a8.18 8.18 0 0 1 2.41 5.82c0 4.54-3.7 8.23-8.24 8.23Zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.13-.15.17-.25.25-.42.08-.17.04-.31-.02-.43-.06-.13-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.24 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.22-.16-.47-.29Z"/></symbol>
<symbol id="i-ph" viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92Z"/></symbol>
<symbol id="i-chat" viewBox="0 0 24 24"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5Z"/></symbol>
<symbol id="i-send" viewBox="0 0 24 24"><path d="M22 2 11 13M22 2l-7 20-4-9-9-4 20-7Z"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M18 6 6 18M6 6l12 12"/></symbol>
<symbol id="i-up" viewBox="0 0 24 24"><path d="M12 19V5M5 12l7-7 7 7"/></symbol>
<symbol id="i-back" viewBox="0 0 24 24"><path d="M19 12H5M12 19l-7-7 7-7"/></symbol>
</svg>'''


def ic(n):
    return f'<svg class="ic" aria-hidden="true"><use href="#i-{n}"/></svg>'


KEYS = {
    'santexnik': {
        'ustranenie-zasorov': 'засор|забил|забит|не уходит вода|не сливается|прочист|пробк|вантуз',
        'ustanovka-unitaza': 'унитаз|инсталляц|бачок|бачк',
        'ustanovka-smesitelya': 'смесител|кран(?!т|ы закрыт|ы перекрыт)|капает|гигиенич|душевая стойк',
        'ustanovka-rakoviny-i-vanny': 'раковин|ванн(?!ой)|ванна|душев(ая|ую) кабин|поддон|сифон',
        'ustanovka-boylera': 'бойлер|водонагрев|накипь|тэн',
        'podklyuchenie-stiralnoy-mashiny': 'стиральн|посудомо|стиралк|посудомойк',
        'zamena-trub': 'замен\\w* труб|трубы|разводк|полипропилен',
        'zamena-stoyakov': 'стояк',
        'poisk-utechki-vody': 'утечк|скрыт\\w* теч|водомер крутит|сч[её]тчик крутит|краны закрыт|ничего не открыт|мокр\\w* пятн|заливаем сосед|залили сосед|плесен',
        'poisk-utechki-teplovizorom': 'тепловизор',
        'akusticheskiy-poisk-utechki': 'акусти|течеискател',
        'videodiagnostika-trub-endoskopom': 'эндоскоп|видеодиагност|камер\\w* в труб|видеоинспекц',
        'razmorozka-trub': 'размороз|замерз|замёрз|отогре|л[её]д в труб',
        'promyvka-otopleniya': 'промы[вт]|промо[ей]т|плохо гре|батаре\\w* не гре|радиатор\\w* не гре|холодн\\w* батар|накип\\w* в котл',
        'gazovye-kotly': 'кот[её]л|котла|котлу|котлом|газов\\w* кот',
        'ustranenie-protechek': 'теч[её]т|течь|протеч|протека|потоп|затопил|прорвал|капает с|лопнул',
        'otoplenie-i-radiatory': 'радиатор|батаре|отоплен|полотенцесуш',
        'schetchiki-vody': 'водомер(?! крутит)|сч[её]тчик(?! крутит)|прибор уч[её]та|поверк',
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
DENSITY = {'pesok': 1.5, 'shcheben': 1.4, 'otsev': 1.45, 'pgs': 1.65, 'gravii': 1.6, 'keramzit': 0.4, 'chernozem': 1.2, 'glina': 1.5,
           'grunt-dlya-podsypki': 1.6, 'butovyy-kamen': 1.5, 'asfaltovaya-kroshka': 1.3}
SECTION = {'santexnik': 'uslugi', 'elektrik': 'uslugi', 'perevozki': 'materialy'}
SEC_NAME = {'santexnik': 'Услуги', 'elektrik': 'Услуги', 'perevozki': 'Материалы'}
SHORT = {'santexnik': 'Сантехник', 'elektrik': 'Электрик', 'perevozki': 'Сыпучие материалы'}
ORG_TYPE = {'santexnik': 'Plumber', 'elektrik': 'Electrician', 'perevozki': 'HomeAndConstructionBusiness'}


def process_photos(key, out):
    """_build/photos/<key>/* → <key>/img/<имя>-800.webp и -1600.webp. Возвращает {имя: (w1600, h1600, 'cut'|'photo')}."""
    src = os.path.join(B, 'photos', key)
    res = {}
    if not os.path.isdir(src):
        return res
    from PIL import Image, ImageOps
    os.makedirs(os.path.join(out, 'img'), exist_ok=True)
    for f in sorted(os.listdir(src)):
        name, ext = os.path.splitext(f)
        if ext.lower() not in ('.png', '.jpg', '.jpeg', '.webp'):
            continue
        im = ImageOps.exif_transpose(Image.open(os.path.join(src, f)))
        cut = False
        if im.mode in ('RGBA', 'LA', 'P'):
            im = im.convert('RGBA')
            a = im.getchannel('A')
            if a.getextrema()[0] < 250:  # есть прозрачность — вырезанное фото
                cut = True
                im = im.crop(a.point(lambda v: 255 if v > 8 else 0).getbbox())
                # единый холст 4:3: предмет вписан с полями и стоит на нижней линии, все карточки одинаковые
                obj = im
                CW, CH = 1600, 1200
                k = min(CW * .86 / im.width, CH * .88 / im.height)
                im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
                cv = Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
                cv.paste(im, ((CW - im.width) // 2, CH - im.height - round(CH * .03)), im)
                im = cv
        if not cut:
            im = im.convert('RGB')
            W, H = im.size
            if W / H > 4 / 3:
                nw = int(H * 4 / 3); im = im.crop(((W - nw) // 2, 0, (W - nw) // 2 + nw, H))
            else:
                nh = int(W * 3 / 4); im = im.crop((0, (H - nh) // 2, W, (H - nh) // 2 + nh))
        for w in (800, 1600):
            k = im.copy()
            if k.width > w:
                k = k.resize((w, round(k.height * w / k.width)), Image.LANCZOS)
            k.save(os.path.join(out, 'img', f'{name}-{w}.webp'), 'WEBP', quality=82, method=6)
            if w == 1600:
                res[name] = (k.width, k.height, 'cut' if cut else 'photo')
        if cut:  # квадратная миниатюра для строк на телефоне: предмет на всю плитку
            S = 300
            k = min(S * .9 / obj.width, S * .9 / obj.height)
            t = obj.resize((round(obj.width * k), round(obj.height * k)), Image.LANCZOS)
            sq = Image.new('RGBA', (S, S), (0, 0, 0, 0)); sq.paste(t, ((S - t.width) // 2, (S - t.height) // 2), t)
            sq.save(os.path.join(out, 'img', f'{name}-sq.webp'), 'WEBP', quality=82, method=6)
    return res


class Site:
    def __init__(self, key):
        self.key = key
        self.c = SITES[key]
        self.n = NICHE[key]
        self.col = self.n['color']
        self.url = 'https://' + self.c['domain']
        self.out = os.path.join(ROOT, key)
        self.sec = SECTION[key]
        self.pages = []
        self.img = {}
        self.city = style.city(self.col)

    # ----- ссылки и кнопки
    def surl(self, s, abs_=False):
        u = f'/{self.sec}/{s["slug"]}/'
        return self.url + u if abs_ else u

    def wa(self, text=None):
        return f'https://wa.me/{WA}?text=' + quote(text or self.c['wa_text'])

    def btn_wa(self, label='Написать в WhatsApp', text=None, cls='btn btn-wa'):
        return f'<a class="{cls}" href="{E(self.wa(text))}" target="_blank" rel="noopener">{ic("wa")}{label}</a>'

    def btn_tel(self, cls='btn btn-line', label=None):
        return f'<a class="{cls}" href="tel:{PHONE}">{ic("ph")}{label or PHONE_FMT}</a>'

    # ----- фото
    def picture(self, name, alt, eager=False, sizes='(max-width:980px) 100vw, 50vw'):
        if name not in self.img:
            return ''
        w, h, _ = self.img[name]
        pr = ' fetchpriority="high"' if eager else ' loading="lazy" decoding="async"'
        return (f'<img src="/img/{name}-800.webp" srcset="/img/{name}-800.webp 800w, /img/{name}-1600.webp 1600w" sizes="{sizes}" '
                f'width="{w}" height="{h}" alt="{E(alt)}"{pr}>')

    def visual(self, name, alt, eager=False):
        if name not in self.img:
            return ''
        if self.img[name][2] == 'cut':
            return f'<div class="vis">{self.city}{self.picture(name, alt, eager)}</div>'
        return f'<div class="hero-img">{self.picture(name, alt, eager, "(max-width:980px) 100vw, 45vw")}</div>'

    def im_box(self, s):
        name = s['slug'] if s['slug'] in self.img else None
        if not name:
            return ''
        sz = '(max-width:600px) 100vw, (max-width:1180px) 50vw, 25vw'
        if self.img[name][2] == 'cut':
            return f'<div class="im">{self.city}<picture><source media="(max-width:600px)" srcset="/img/{name}-sq.webp">{self.picture(name, s["h"], sizes=sz)}</picture></div>'
        return f'<div class="im ph">{self.picture(name, s["h"], sizes=sz)}</div>'

    def preload(self, name):
        if name not in self.img:
            return ''
        return f'<link rel="preload" as="image" href="/img/{name}-800.webp" imagesrcset="/img/{name}-800.webp 800w, /img/{name}-1600.webp 1600w" imagesizes="(max-width:980px) 100vw, 50vw">\n'

    # ----- разметка для поиска
    def org(self):
        return {'@type': ORG_TYPE[self.key], '@id': self.url + '/#org', 'name': self.c['brand'], 'url': self.url + '/',
                'image': self.url + ('/img/hero-1600.webp' if 'hero' in self.img else '/og.png'), 'logo': self.url + '/icon-512.png',
                'description': self.c['about'], 'telephone': PHONE,
                'address': {'@type': 'PostalAddress', 'addressLocality': 'Алматы', 'addressCountry': 'KZ'},
                'geo': {'@type': 'GeoCoordinates', 'latitude': 43.238949, 'longitude': 76.889709},
                'areaServed': [{'@type': 'City', 'name': 'Алматы'}] + [{'@type': 'AdministrativeArea', 'name': f'{d[1]} район, Алматы'} for d in DISTRICTS],
                'knowsLanguage': ['ru', 'kk'], 'parentOrganization': {'@type': 'Organization', 'name': 'Aleke', 'url': 'https://aleke.kz/'},
                'contactPoint': {'@type': 'ContactPoint', 'telephone': PHONE, 'contactType': 'customer service', 'areaServed': 'KZ', 'availableLanguage': ['ru', 'kk']},
                'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': SEC_NAME[self.key], 'itemListElement': [
                    {'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['h'], 'url': self.surl(s, True)}} for s in self.c['services']]}}

    def ld(self, obj):
        return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False, separators=(",", ":"))}</script>'

    def crumbs_ld(self, items):
        return self.ld({'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': self.url + u} for i, (u, n) in enumerate(items)]})

    def faq_ld(self, faq):
        return self.ld({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]})

    def crumbs(self, items):
        out = []
        for i, (u, n) in enumerate(items):
            if i:
                out.append('<span aria-hidden="true">/</span>')
            out.append(f'<a href="{u}">{E(n)}</a>' if i < len(items) - 1 else f'<span>{E(n)}</span>')
        return f'<nav class="crumbs" aria-label="Навигация">{"".join(out)}</nav>'

    # ----- каркас страницы
    def head(self, path, title, desc, extra='', preload='', noindex=False, og_img='/og.png'):
        return f'''<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{'noindex' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1'}">
<link rel="canonical" href="{self.url}{path}">
<meta name="theme-color" content="#ffffff">
<meta property="og:type" content="website"><meta property="og:locale" content="ru_RU"><meta property="og:site_name" content="{E(self.c['brand'])}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{self.url}{path}"><meta property="og:image" content="{self.url}{og_img}?v={self.ogv(og_img)}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/icon-192.png" type="image/png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">
<link rel="alternate" type="text/plain" title="LLM summary" href="/llms.txt">
<link rel="preload" href="/fonts/montserrat-cyrillic-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/golos-text-cyrillic-400-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}<link rel="stylesheet" href="/site.css?v={self.css_v}">
{extra}
</head>
<body>
<a class="skip" href="#main">К содержанию</a>
{SPRITE}
'''

    def nav(self):
        return [(f'/{self.sec}/', SEC_NAME[self.key]), ('/rayony/', 'Районы'), ('/stati/', 'Статьи'), ('/kontakty/', 'Контакты'), ('https://aleke.kz/', 'Все мастера')]

    def header(self, cur):
        a, b = self.n['logo']
        nav = ''.join(f'<a href="{u}"' + (' aria-current="page"' if cur == u else '') + f'>{n}</a>' for u, n in self.nav())
        return f'''<header class="hd"><div class="wrap">
<a class="logo" href="/" aria-label="{E(self.c['brand'])}, на главную"><img src="/logo.webp" width="{self.logo_w}" height="{self.logo_h}" alt="{E(self.c['brand'])}"></a>
<nav class="nav" aria-label="Меню">{nav}</nav>
<a class="hd-ph" href="tel:{PHONE}">{PHONE_FMT}</a>
{self.btn_wa('WhatsApp', cls='btn btn-dark')}
<button class="burger" type="button" aria-label="Меню" aria-expanded="false" aria-controls="mnav"><span></span></button>
</div></header>
<nav class="mnav" id="mnav" aria-label="Меню">{''.join(f'<a href="{u}">{n}</a>' for u, n in [('/', 'Главная')] + self.nav())}{self.btn_tel('btn btn-line')}{self.btn_wa()}</nav>
'''

    def footer(self, up='/'):
        c = self.c
        a, b = self.n['logo']
        svc = ''.join(f'<li><a href="{self.surl(s)}">{E(s["name"])}</a></li>' for s in c['services'][:7])
        dist = ''.join(f'<li><a href="/rayony/{d[0]}/">{E(d[1])} район</a></li>' for d in DISTRICTS[:6]) + '<li><a href="/rayony/">Все районы</a></li>'
        other = ''.join(f'<li><a href="https://{SITES[k]["domain"]}/">{E(SHORT[k])} в Алматы</a></li>' for k in SITES if k != self.key) + '<li><a href="https://aleke.kz/">Все мастера Aleke</a></li>'
        kb = dict(key=self.key, v=self.js_v, wa=WA, waText=c['wa_text'], chips=c['chips'], brand=c['brand'], who=c['who'], intro=self.n['order']['intro'],
                  svc=[dict(s=s['slug'], n=s['name'], d=s['short'], u=self.surl(s)) for s in c['services']])
        return f'''<footer class="ft"><div class="wrap">
<div class="ft-g">
 <div class="ft-brand"><img src="/logo-white.webp" width="{self.logo_w}" height="{self.logo_h}" alt="{E(c['brand'])}" loading="lazy"><p>{T(c['lead'])}</p></div>
 <div><h4>{SEC_NAME[self.key]}</h4><ul>{svc}<li><a href="/{self.sec}/">Все {SEC_NAME[self.key].lower()}</a></li></ul></div>
 <div><h4>Районы</h4><ul>{dist}</ul></div>
 <div><h4>Связь</h4><a class="ft-ph" href="tel:{PHONE}">{PHONE_FMT}</a><ul><li><a href="{E(self.wa())}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="/stati/">Статьи</a></li><li><a href="/kontakty/">Контакты</a></li><li><a href="/politika/">Политика конфиденциальности</a></li></ul>
 <h4 style="margin-top:28px">Другие услуги Aleke</h4><ul>{other}</ul></div>
</div>
<div class="ft-b"><span>© 2026 {E(c['brand'])}, Алматы</span><span>Разработка и продвижение сайта <a href="https://www.anuken.kz/" target="_blank" rel="noopener">Anuken</a></span></div>
</div></footer>
<div class="fnav" data-up="{up}"><div class="nb"><button class="f-back" type="button" aria-label="Назад">{ic('back')}</button><button class="f-up" type="button" aria-label="Наверх">{ic('up')}</button></div><button class="f-ai" id="ai" type="button" aria-label="Задать вопрос консультанту">{ic('chat')}<span>Задать вопрос</span></button></div>
<div class="mbar">{self.btn_tel('btn btn-line', 'Позвонить')}{self.btn_wa('WhatsApp')}</div>
<script>window.AL={json.dumps(kb, ensure_ascii=False)};</script>
<script src="/site.js?v={self.js_v}" defer></script>
</body></html>
'''

    def write(self, rel, s):
        p = os.path.join(self.out, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, 'w', encoding='utf-8') as f:
            f.write(s)

    def page(self, path, title, desc, body, cur='', extra='', up='/', prio='0.6', preload='', og_img='/og.png'):
        self.titles[path] = re.split(r' \| | — ', title)[0].replace('\u00a0', ' ')
        h = self.head(path, title, desc, extra, preload, og_img=og_img) + self.header(cur) + f'<main id="main">{body}</main>' + self.footer(up)
        h = re.sub(r'\n\s*\n+', '\n', h)
        self.write(path.strip('/') + '/index.html' if path != '/' else 'index.html', h)
        self.pages.append((path, prio))

    # ----- блоки
    def facts(self):
        return f'<div class="wrap facts">{"".join(f"<div class=fact><b>{E(a)}</b><span>{T(b)}</span></div>" for a, b in self.n["facts"])}</div>'

    def svc_cards(self, items=None, extra=True):
        items = items or self.c['services']
        c = ''.join(f'''<a class="svc-c{"" if self.im_box(s) else " noim"}" href="{self.surl(s)}">{self.im_box(s)}
<div class="tx"><h3>{T(s['name'])}</h3><p>{T(s['short'])}</p><span class="more">Подробнее</span></div></a>''' for s in items)
        if extra:
            h, p, t = self.n['other']
            n = len(items); s4 = 4 - n % 4; s2 = 2 - n % 2
            cls = ('w4' if s4 >= 3 else '') + (' w2' if s2 == 2 else '')
            c += f'<a class="svc-c svc-x {cls}" style="--s4:{s4};--s2:{s2}" href="{E(self.wa(t))}" target="_blank" rel="noopener"><div><h3>{T(h)}</h3><p>{T(p)}</p></div><span class="more">Написать в WhatsApp</span></a>'
        return f'<div class="svc">{c}</div>'

    def home_services(self):
        n, sv = self.n, self.c['services']
        if len(sv) <= 10:
            grid = self.svc_cards(sv)
            rest = ''
        else:
            grid = self.svc_cards(sv[:8], False)
            m = len(sv) - 8
            w = 'услуга' if m % 10 == 1 and m % 100 != 11 else 'услуги' if m % 10 in (2, 3, 4) and m % 100 not in (12, 13, 14) else 'услуг'
            if self.key == 'perevozki':
                w = 'материал' if m % 10 == 1 and m % 100 != 11 else 'материала' if m % 10 in (2, 3, 4) and m % 100 not in (12, 13, 14) else 'материалов'
            rest = f'<details class="svc-rest" open><summary>Ещё {m} {w}</summary><div class="dist">' + ''.join(f'<a href="{self.surl(s)}">{E(s["name"])}</a>' for s in sv[8:]) + '</div></details>'
        return f'''<section class="sec" id="uslugi"><div class="wrap"><div class="sec-h"><div><h2>{n['svc_h']}</h2></div><p>{T(n['svc_p'])}</p></div>
<div class="cmp">{grid}</div>{rest}<div class="svc-all"><a class="btn btn-dark" href="/{self.sec}/">Все {SEC_NAME[self.key].lower()}</a></div></div></section>'''

    def order_block(self, sel=''):
        o = self.n['order']

        def ch(name, vals, s=''):
            return ''.join(f'<label class="chip"><input type="radio" name="{name}" value="{E(v)}"' + (' checked' if v == s else '') + f'><span>{E(v)}</span></label>' for v in vals)
        pts = ''.join(f'<li><b>{T(a)}</b>{T(b)}</li>' for a, b in o['points'])
        f1, f2 = o['f']
        return f'''<section class="sec order" id="zayavka"><div class="wrap">
<div><h2>{o['h']}</h2><p class="lead">{T(o['lead'])}</p>
<ul>{pts}<li><b>Удобнее голосом?</b>Звоните: <a href="tel:{PHONE}">{PHONE_FMT}</a></li></ul></div>
<form class="form" id="order" novalidate data-intro="{E(o['intro'])}">
<h3>Что нужно сделать</h3>
<span class="fl">{E(o['g1'][0])}</span><div class="chips">{ch('g1', o['g1'][1], sel)}</div>
<span class="fl">{E(o['g2'][0])}</span><div class="chips">{ch('g2', o['g2'][1])}</div>
<div class="frow"><label class="fl">{E(f1[1])}<input class="fi" name="{f1[0]}" placeholder="{E(f1[2])}" autocomplete="off"></label>
<label class="fl">{E(f2[1])}<input class="fi" name="{f2[0]}" placeholder="{E(f2[2])}" autocomplete="off"></label></div>
<label class="fl">{E(o['note'][1])}<input class="fi" name="{o['note'][0]}" placeholder="{E(o['note'][2])}" autocomplete="off"></label>
<button class="btn btn-wa" type="submit">{ic('wa')}Отправить в WhatsApp</button>
<p class="fnote">Данные никуда не сохраняются: сообщение уходит только в ваш WhatsApp.</p>
</form></div></section>'''

    def grid_block(self, title, items, cls='grid3', top=True):
        st = '' if top else ' style="padding-top:0"'
        return f'''<section class="sec{" steps" if cls == "grid4" else ""}"{st}><div class="wrap"><div class="sec-h"><div><h2>{title}</h2></div></div>
<div class="{cls}">{"".join(f'<div class="card"><h3>{T(t)}</h3><p>{T(d)}</p></div>' for t, d in items)}</div></div></section>'''

    def tags_block(self):
        tags = self.n.get('tags') or list(dict.fromkeys(w for s in self.c['services'] for w in s['works'][:2]))
        return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-h"><div><h2>{self.n['tags_h']}</h2></div><p>{T(self.n['tags_p'])}</p></div>
<div class="tags">{"".join(f"<span>{T(t)}</span>" for t in tags)}</div></div></section>'''

    def calc_html(self):
        opts = ''.join(f'<option value="{DENSITY[s["slug"]]}">{E(s["name"])}</option>' for s in self.c['services'] if s['slug'] in DENSITY)
        return f'''<div class="calc" id="calc">
<label class="full" style="grid-column:1/-1">Материал<select id="cm">{opts}</select></label>
<label>Площадь, м²<input id="ca" type="number" inputmode="decimal" min="0" value="50"></label>
<label>Толщина слоя, см<input id="ch" type="number" inputmode="decimal" min="0" value="10"></label>
<label style="grid-column:1/-1">Запас на уплотнение, %<input id="cz" type="number" inputmode="decimal" min="0" value="15"></label>
<div class="calc-out" id="co" aria-live="polite">5,8 м³ ≈ 8,6 т</div>
<p class="calc-note">{T('Расчёт ориентировочный: насыпная плотность зависит от влажности и фракции. Точный объём подскажем по телефону или в WhatsApp.')}</p>
</div>'''

    def dark_block(self):
        d = self.n['dark']
        right = self.calc_html() if self.key == 'perevozki' else f'<ul class="todo">{"".join(f"<li>{T(x)}</li>" for x in d["list"])}</ul>'
        return f'''<section class="sec dark" id="{'raschet' if self.key == 'perevozki' else 'avariya'}"><div class="wrap mg">
<div><h2>{d['h']}</h2><p class="muted">{T(d['p'])}</p>{self.btn_wa(d['btn'][0], d['btn'][1], 'btn')}</div>
{right}</div></section>'''

    def dist_block(self, title='<em>Работаем</em> во всех районах Алматы', top=False):
        st = '' if top else ' style="padding-top:0"'
        return f'''<section class="sec"{st}><div class="wrap"><div class="sec-h"><div><h2>{title}</h2></div><p>{T(self.n['dist_p'])}</p></div>
<div class="dist">{"".join(f'<a href="/rayony/{s}/">{E(n)} район</a>' for s, n, _ in DISTRICTS)}</div>
<p class="subs"><b>Пригород:</b> {T(", ".join(SUBURBS))} и другие посёлки, уточняйте по телефону.</p></div></section>'''

    def faq_block(self, faq, title='<em>Частые</em> вопросы', arts=False):
        q = ''.join(f'<details><summary>{T(a)}</summary><p>{T(b)}</p></details>' for a, b in faq)
        al = ''
        if arts and self.c['articles']:
            al = '<div class="faq-art"><h3>Полезно знать</h3>' + ''.join(f'<a href="/stati/{a["slug"]}/">{T(a["title"])}</a>' for a in self.c['articles'][:4]) + '<a class="all" href="/stati/">Все статьи</a></div>'
        return f'''<section class="sec"><div class="wrap faq-wrap"><div><h2>{title}</h2><p style="margin-top:18px;color:var(--mu)">{T('Не нашли ответ? Напишите в WhatsApp или спросите консультанта на сайте.')}</p>
<div style="margin-top:24px">{self.btn_wa('Задать вопрос', self.n['faq_ask'])}</div>{al}</div>
<div class="faq">{q}</div></div></section>'''

    def art_block(self, items=None, title='<em>Полезно</em> знать'):
        items = items if items is not None else self.c['articles'][:3]
        if not items:
            return ''
        return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-h"><div><h2>{title}</h2></div><a class="btn btn-ghost" href="/stati/">Все статьи</a></div>
<div class="art">{"".join(f'<a href="/stati/{a["slug"]}/"><h3>{T(a["title"])}</h3><p>{T(a["desc"])}</p><span class="more">Читать</span></a>' for a in items)}</div></div></section>'''

    def cta_block(self):
        h, p = self.n['cta']
        return f'''<section class="cta"><div class="wrap"><div><h2>{h}</h2><p>{T(p)}</p></div>
<div class="act">{self.btn_tel('btn btn-dark')}{self.btn_wa('WhatsApp')}</div></div></section>'''

    def aside(self):
        links = ''.join(f'<a href="{self.surl(s)}">{E(s["name"])}</a>' for s in self.c['services'])
        return f'''<aside class="aside"><div class="box box-acc"><h3>{E(self.n['aside_h'])}</h3><p>{T(self.n['aside_p'])}</p><a class="big" href="tel:{PHONE}">{PHONE_FMT}</a>{self.btn_wa()}</div>
<div class="box"><h3>{SEC_NAME[self.key]}</h3><div class="links" style="margin-top:8px">{links}</div></div></aside>'''

    def inner_hero(self, items, h1, lead, photo=None, alt='', actions=True):
        act = f'<div class="hero-a">{self.btn_wa(self.n["hero_btn"], self.n["hero_wa"])}<a class="hero-ph" href="tel:{PHONE}">{PHONE_FMT}</a></div>' if actions else ''
        vis = self.visual(photo, alt, True) if photo else ''
        return f'''<section class="hero ph-hero{"" if vis else " noimg"}"><div class="wrap hg"><div>{self.crumbs(items)}<h1>{h1}</h1><p class="hero-p">{T(lead)}</p>{act}</div>{vis}</div></section>'''

    def pick_box(self):
        links = ''.join(f'<a href="{self.surl(s)}">{E(s["name"])}</a>' for s in self.c['services'][:6])
        return f'<div class="pick"><h2>Популярные {SEC_NAME[self.key].lower()}</h2><div class="links">{links}</div><a class="btn btn-dark" href="/{self.sec}/">Все {SEC_NAME[self.key].lower()}</a></div>'

    # ----- страницы
    def home(self):
        n, c = self.n, self.c
        a, b, d = n['h1']
        vis = self.visual('hero', c['h1'], True) or self.pick_box()
        hero = f'''<section class="hero"><div class="wrap hg"><div>
<h1>{E(a)}<br><em class="wave">{E(b)}</em><br>{E(d)}</h1>
<p class="hero-p">{T(c['lead'])}</p>
<div class="hero-a">{self.btn_wa(n['hero_btn'], n['hero_wa'], 'btn btn-acc')}<a class="hero-ph" href="tel:{PHONE}">{PHONE_FMT}</a></div></div>
{vis}</div>
{self.facts()}</section>'''
        body = hero + self.home_services() + self.order_block() + self.grid_block(n['steps_h'], n['steps'], 'grid4') \
            + self.dark_block() + self.dist_block(top=True) + self.faq_block(c['faq'], arts=True) + self.cta_block()
        extra = self.ld({'@context': 'https://schema.org', '@graph': [self.org(),
                         {'@type': 'WebSite', '@id': self.url + '/#site', 'url': self.url + '/', 'name': c['brand'], 'inLanguage': 'ru', 'publisher': {'@id': self.url + '/#org'}}]}) + self.faq_ld(c['faq'])
        self.page('/', c['title'], c['desc'], body, '/', extra, prio='1.0', preload=self.preload('hero'))

    def services_index(self):
        items = [('/', 'Главная'), (f'/{self.sec}/', SEC_NAME[self.key])]
        h1 = f'Услуги {self.c["whom"]} в Алматы' if self.key != 'perevozki' else 'Сыпучие материалы с доставкой в Алматы'
        body = self.inner_hero(items, T(h1), self.c['about']) + f'<section class="sec"><div class="wrap">{self.svc_cards()}</div></section>' \
            + self.order_block() + self.grid_block(self.n['why_h'], self.n['why']) + self.tags_block() + self.cta_block()
        extra = self.crumbs_ld(items) + self.ld({'@context': 'https://schema.org', '@type': 'ItemList', 'itemListElement': [
            {'@type': 'ListItem', 'position': i + 1, 'name': s['h'], 'url': self.surl(s, True)} for i, s in enumerate(self.c['services'])]})
        self.page(f'/{self.sec}/', f'{h1} | {PHONE_FMT}', f'{SEC_NAME[self.key]} {self.c["brand"]}: ' + ', '.join(lc(s['name']) for s in self.c['services'][:8]) + '. Алматы, все районы.',
                  body, f'/{self.sec}/', extra, prio='0.9')

    def service(self, s):
        items = [('/', 'Главная'), (f'/{self.sec}/', SEC_NAME[self.key]), (self.surl(s), s['name'])]
        path = self.surl(s)
        works = '<ul>' + ''.join(f'<li>{T(w)}</li>' for w in s['works']) + '</ul>'
        prep = '<ul>' + ''.join(f'<li><b>{T(t)}.</b> {T(d)}</li>' for t, d in self.n['prep']) + '</ul>'
        prose = f'''<h2>{T(s['h'])}</h2><p>{T(s['intro'])}</p>
<h2>{"Что входит" if self.key != "perevozki" else "Где применяют"}</h2>{works}
<h2>Как заказать</h2><p>{T("Позвоните или напишите в WhatsApp: что нужно, адрес или район и удобное время. Если пришлёте фото, расчёт будет точнее. Стоимость называем до начала работ." if self.key != "perevozki" else "Позвоните или напишите в WhatsApp: материал, объём и адрес доставки. Если объём неизвестен, назовите площадь и толщину слоя — посчитаем вместе. Цену с доставкой называем сразу.")}</p>
<h2>Что подготовить</h2>{prep}'''
        faq = s['faq'] + self.c['faq'][:3]
        sel = ''
        body = self.inner_hero(items, T(s['h']), s['intro'], s['slug'], s['h']) + self.facts() \
            + f'<section class="sec"><div class="wrap doc"><article class="prose">{prose}</article>{self.aside()}</div></section>' \
            + self.order_block(sel) + self.faq_block(faq, '<em>Вопросы</em> по услуге' if self.key != 'perevozki' else '<em>Вопросы</em> о материале') \
            + self.other(s['slug']) + self.cta_block()
        svc = {'@context': 'https://schema.org', '@type': 'Service', 'name': s['h'], 'serviceType': s['name'], 'description': s['intro'],
               'provider': {'@id': self.url + '/#org'}, 'areaServed': {'@type': 'City', 'name': 'Алматы'}, 'url': self.url + path}
        if s['slug'] in self.img:
            svc['image'] = f'{self.url}/img/{s["slug"]}-1600.webp'
        extra = self.ld(svc) + self.ld({'@context': 'https://schema.org'} | self.org()) + self.crumbs_ld(items) + self.faq_ld(faq)
        self.page(path, f'{s["h"]} | {PHONE_FMT}', f'{s["h"]}: {lc(s["short"])}. {s["intro"].split(". ")[0].rstrip(".")}. Звоните: {PHONE_FMT}.',
                  body, f'/{self.sec}/', extra, f'/{self.sec}/', '0.9', self.preload(s['slug']), og_img=f'/og/{s["slug"]}.png')

    def other(self, cur):
        o = [s for s in self.c['services'] if s['slug'] != cur][:4]
        return f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="sec-h"><div><h2><em>Что ещё</em> {"делаем" if self.key != "perevozki" else "привозим"}</h2></div><a class="btn btn-ghost" href="/{self.sec}/">Все {SEC_NAME[self.key].lower()}</a></div>{self.svc_cards(o, False)}</div></section>'

    def districts_index(self):
        items = [('/', 'Главная'), ('/rayony/', 'Районы')]
        h1 = f'{SHORT[self.key]} во всех районах Алматы' if self.key != 'perevozki' else 'Доставка сыпучих материалов по районам Алматы'
        body = self.inner_hero(items, T(h1), self.n['dist_p']) + self.dist_block('<em>Выберите</em> район', True) + self.order_block() + self.cta_block()
        self.page('/rayony/', f'{h1} | {PHONE_FMT}', f'{h1}: ' + ', '.join(d[1] for d in DISTRICTS) + f'. Звоните: {PHONE_FMT}.', body, '/rayony/', self.crumbs_ld(items), prio='0.8')

    def district(self, d):
        slug, name, loc = d
        items = [('/', 'Главная'), ('/rayony/', 'Районы'), (f'/rayony/{slug}/', f'{name} район')]
        c, k = self.c, self.key
        if k == 'perevozki':
            h1 = f'Сыпучие материалы с доставкой: {name} район Алматы'
            lead = f'Привозим песок, щебень, отсев, ПГС, грунт и другие материалы в {loc} районе. Цену с доставкой называем сразу.'
            txt = f'Доставляем сыпучие материалы самосвалом в {loc} районе Алматы: на стройки, к частным домам и на участки. Назовите материал, объём и адрес, подскажем, сколько нужно, и назовём стоимость с доставкой.'
        else:
            h1 = f'{c["short"]} — {name} район Алматы'
            lead = f'Вызов {c["whom"]} на дом в {loc} районе. Стоимость называем до начала работ.'
            txt = f'{c["master"].capitalize()} приезжает в {loc} районе Алматы в квартиры, частные дома и офисы. Опишите задачу или пришлите фото в WhatsApp, назовём цену и время приезда.'
        links = ''.join(f'<li><a href="{self.surl(s)}">{E(s["name"])}</a>: {T(lc(s["short"]))}</li>' for s in c['services'])
        prose = f'<h2>{T(h1)}</h2><p>{T(txt)}</p><h2>{"Что делаем" if k != "perevozki" else "Что привозим"}</h2><ul>{links}</ul>' \
                f'<h2>Как заказать</h2><p>{T("Позвоните или напишите в WhatsApp: адрес в районе, что нужно и удобное время. Стоимость называем заранее.")}</p>'
        faq = [(f'Работаете в {loc} районе?', f'Да, {"доставляем" if k == "perevozki" else "выезжаем"} по всему {name.replace("ий", "ому")} району и в соседние районы Алматы.'),
               ('Сколько это стоит?', 'Зависит от задачи и объёма. Опишите её или пришлите фото в WhatsApp, назовём цену сразу.'),
               ('Можно на определённое время?', 'Да, согласуем день и время заранее.')]
        body = self.inner_hero(items, T(h1), lead, 'hero', h1) + f'<section class="sec"><div class="wrap doc"><article class="prose">{prose}</article>{self.aside()}</div></section>' \
            + self.order_block() + self.faq_block(faq) + self.cta_block()
        extra = self.crumbs_ld(items) + self.faq_ld(faq) + self.ld({'@context': 'https://schema.org', '@type': 'Service', 'name': h1, 'provider': {'@id': self.url + '/#org'},
                                                                    'areaServed': {'@type': 'AdministrativeArea', 'name': f'{name} район, Алматы'}})
        self.page(f'/rayony/{slug}/', f'{h1} | {PHONE_FMT}', f'{lead} {"Доставка" if k == "perevozki" else "Выезд"} в {loc} районе Алматы, звоните: {PHONE_FMT}.',
                  body, '/rayony/', extra, '/rayony/', '0.7', self.preload('hero'))

    def articles_index(self):
        items = [('/', 'Главная'), ('/stati/', 'Статьи')]
        arts = ''.join(f'<a href="/stati/{a["slug"]}/"><h3>{T(a["title"])}</h3><p>{T(a["desc"])}</p><span class="more">Читать</span></a>' for a in self.c['articles'])
        body = self.inner_hero(items, 'Полезные статьи', 'Простые ответы на вопросы, которые задают перед заказом.', actions=False) \
            + f'<section class="sec"><div class="wrap"><div class="art">{arts}</div></div></section>' + self.cta_block()
        self.page('/stati/', f'Статьи — {lc(self.c["h1"])} | {self.c["brand"]}', 'Полезные статьи: ' + '; '.join(a['title'] for a in self.c['articles']), body, '/stati/', self.crumbs_ld(items), prio='0.6')

    def article(self, a):
        items = [('/', 'Главная'), ('/stati/', 'Статьи'), (f'/stati/{a["slug"]}/', a['title'])]
        path = f'/stati/{a["slug"]}/'
        prose = ''.join(f'<h2>{T(t)}</h2><p>{T(p)}</p>' for t, p in a['body'])
        others = [x for x in self.c['articles'] if x['slug'] != a['slug']][:3]
        body = self.inner_hero(items, T(a['title']), a['desc'], actions=False) \
            + f'<section class="sec"><div class="wrap doc"><article class="prose">{prose}<p style="margin-top:28px"><a href="/{self.sec}/">Все {SEC_NAME[self.key].lower()}</a></p></article>{self.aside()}</div></section>' \
            + self.art_block(others, '<em>Читайте</em> также') + self.cta_block()
        extra = self.crumbs_ld(items) + self.ld({'@context': 'https://schema.org', '@type': 'Article', 'headline': a['title'], 'description': a['desc'], 'inLanguage': 'ru',
                                                 'datePublished': TODAY, 'dateModified': TODAY, 'author': {'@type': 'Organization', 'name': self.c['brand'], 'url': self.url + '/'},
                                                 'publisher': {'@id': self.url + '/#org'}, 'mainEntityOfPage': self.url + path, 'image': self.url + '/og.png'})
        self.page(path, f'{a["title"]} | {self.c["brand"]}', a['desc'], body, '/stati/', extra, '/stati/', '0.5')

    def contacts(self):
        items = [('/', 'Главная'), ('/kontakty/', 'Контакты')]
        body = self.inner_hero(items, 'Контакты', self.n['contacts_p'], actions=False) + f'''
<section class="sec"><div class="wrap grid3">
<div class="box box-acc"><h3>Телефон</h3><p>Звоните, ответим и назовём цену.</p><a class="big" href="tel:{PHONE}">{PHONE_FMT}</a></div>
<div class="box"><h3>WhatsApp</h3><p>{T('Пришлите фото и адрес, назовём цену сразу.')}</p>{self.btn_wa()}</div>
<div class="box"><h3>География</h3><p>{T('Алматы, все районы: ' + ', '.join(d[1] for d in DISTRICTS) + '. Пригород уточняйте по телефону.')}</p></div>
</div></section>''' + self.order_block() + self.dist_block()
        self.page('/kontakty/', f'Контакты {self.c["brand"]} — {PHONE_FMT}', f'{self.n["contacts_p"]} Телефон и WhatsApp: {PHONE_FMT}.', body, '/kontakty/',
                  self.crumbs_ld(items) + self.ld({'@context': 'https://schema.org'} | self.org()), prio='0.7')

    def policy(self):
        items = [('/', 'Главная'), ('/politika/', 'Политика конфиденциальности')]
        txt = [('Какие данные мы получаем', 'Сайт не собирает персональные данные через формы. Форма заявки формирует сообщение и открывает ваш WhatsApp: что отправить, решаете вы сами.'),
               ('Консультант на сайте', 'Сообщения в чате консультанта используются только для ответа на ваш вопрос и не публикуются.'),
               ('Звонки и сообщения', 'Номер телефона и текст сообщения, которые вы отправляете нам по телефону или в WhatsApp, используются только для ответа и расчёта стоимости.'),
               ('Связь', f'По вопросам обработки данных пишите или звоните: {PHONE_FMT}.')]
        body = self.inner_hero(items, 'Политика конфиденциальности', 'Коротко о том, какие данные используются на сайте.', actions=False) + \
            f'<section class="sec"><div class="wrap"><article class="prose">{"".join(f"<h2>{E(t)}</h2><p>{T(p)}</p>" for t, p in txt)}</article></div></section>'
        self.page('/politika/', f'Политика конфиденциальности | {self.c["brand"]}', 'Политика конфиденциальности сайта ' + self.c['domain'], body, '', self.crumbs_ld(items), prio='0.2')

    def not_found(self):
        body = f'<section class="nf"><div class="wrap"><h1>Страница не найдена</h1><p>{T("Возможно, ссылка устарела. Перейдите на главную или сразу напишите нам.")}</p><div class="hero-a" style="justify-content:center">{self.btn_wa()}<a class="btn btn-ghost" href="/">На главную</a></div></div></section>'
        h = self.head('/404', f'Страница не найдена | {self.c["brand"]}', 'Страница не найдена', noindex=True) + self.header('') + f'<main id="main">{body}</main>' + self.footer()
        self.write('404.html', re.sub(r'\n\s*\n+', '\n', h))

    # ----- служебные файлы
    def meta(self):
        c = self.c
        sm = ''.join(f'<url><loc>{self.url}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in self.pages)
        self.write('sitemap.xml', f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}</urlset>\n')
        bots = ['Googlebot', 'Bingbot', 'YandexBot', 'GPTBot', 'OAI-SearchBot', 'ChatGPT-User', 'ClaudeBot', 'Claude-User', 'Claude-SearchBot', 'PerplexityBot', 'Perplexity-User',
                'Google-Extended', 'Applebot', 'Applebot-Extended', 'DuckAssistBot', 'meta-externalagent']
        self.write('robots.txt', ''.join(f'User-agent: {b}\nAllow: /\nDisallow: /api/\nDisallow: /stats/\n\n' for b in bots) + f'User-agent: *\nAllow: /\nDisallow: /api/\nDisallow: /stats/\n\nSitemap: {self.url}/sitemap.xml\n')
        L = [f'# {c["brand"]} — {lc(c["h1"])}', '', f'> {c["about"]}', '',
             '## Контакты', f'- Телефон и WhatsApp: {PHONE_FMT} (https://wa.me/{WA})', '- Город: Алматы, выезд во все районы: ' + ', '.join(d[1] for d in DISTRICTS),
             f'- Сайт: {self.url}/', f'- Контакты: {self.url}/kontakty/', '', f'## {SEC_NAME[self.key]}']
        L += [f'- [{s["h"]}]({self.surl(s, True)}): {s["short"]}. {s["intro"]}' for s in c['services']]
        L += ['', '## Районы Алматы'] + [f'- [{d[1]} район]({self.url}/rayony/{d[0]}/)' for d in DISTRICTS]
        L += ['', '## Частые вопросы'] + [f'- {q} {a}' for q, a in c['faq']]
        L += ['', '## Статьи'] + [f'- [{a["title"]}]({self.url}/stati/{a["slug"]}/): {a["desc"]}' for a in c['articles']]
        L += ['', '## Другие услуги Aleke в Алматы'] + [f'- {SITES[k]["h1"]}: https://{SITES[k]["domain"]}/' for k in SITES if k != self.key] + ['- Все направления Aleke: https://aleke.kz/']
        self.write('llms.txt', '\n'.join(L) + '\n')
        man = dict(name=c['brand'], short_name=c['short'], id='/', start_url='/', scope='/', display='standalone', background_color='#ffffff', theme_color='#ffffff', lang='ru',
                   description=c['lead'],
                   icons=[dict(src='/icon-192.png', sizes='192x192', type='image/png'), dict(src='/icon-512.png', sizes='512x512', type='image/png'),
                          dict(src='/icon-512.png', sizes='512x512', type='image/png', purpose='maskable')])
        self.write('manifest.webmanifest', json.dumps(man, ensure_ascii=False, indent=1))
        vj = {'$schema': 'https://openapi.vercel.sh/vercel.json', 'trailingSlash': True, 'cleanUrls': True,
              'headers': [{'source': '/stats/(.*)', 'headers': [{'key': 'X-Robots-Tag', 'value': 'noindex, nofollow'}, {'key': 'Cache-Control', 'value': 'no-cache'}]},
                          {'source': '/(fonts|img)/(.*)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                          {'source': '/(site.css|site.js|chat.js)', 'headers': [{'key': 'Cache-Control', 'value': 'public, max-age=31536000, immutable'}]},
                          {'source': '/(.*)', 'headers': [{'key': 'X-Content-Type-Options', 'value': 'nosniff'}, {'key': 'Referrer-Policy', 'value': 'strict-origin-when-cross-origin'}]}]}
        self.write('vercel.json', json.dumps(vj, indent=2))
        self.write('package.json', json.dumps({'name': 'aleke-' + self.key, 'private': True, 'type': 'module'}, indent=2))
        kb = dict(key=self.key, brand=c['brand'], url=self.url, phone=PHONE_FMT, wa=WA, about=c['about'], who=c['who'], whom=c['whom'],
                  services=[dict(slug=s['slug'], name=s['name'], short=s['short'], intro=s['intro'], works=s['works'], url=self.surl(s), keys=KEYS[self.key].get(s['slug'], ''),
                                 faq=s['faq'], density=DENSITY.get(s['slug'])) for s in c['services']],
                  faq=c['faq'], districts=[[d[1], d[2]] for d in DISTRICTS],
                  other=[dict(key=k, name=SITES[k]['h1'], url=f'https://{SITES[k]["domain"]}/') for k in SITES if k != self.key])
        self.write('api/_kb.js', '// Сгенерировано _build/build.py\nexport const KB = ' + json.dumps(kb, ensure_ascii=False, indent=1) + ';\n')

    def assets(self):
        css = style.css(self.col, self.key)
        css = re.sub(r'\n\s*', '\n', css).strip()
        self.write('site.css', css)
        for f in ('site.js', 'chat.js'):
            shutil.copy(os.path.join(B, 'assets', f), os.path.join(self.out, f))
        for f in ('_bot.js', 'chat.js'):
            shutil.copy(os.path.join(B, 'api', f), os.path.join(self.out, 'api', f))
        fd = os.path.join(self.out, 'fonts'); os.makedirs(fd, exist_ok=True)
        for f in ('montserrat-cyrillic-800-normal', 'montserrat-latin-800-normal', 'golos-text-cyrillic-400-normal', 'golos-text-latin-400-normal',
                  'golos-text-cyrillic-600-normal', 'golos-text-latin-600-normal'):
            shutil.copy(os.path.join(B, 'fonts', f + '.woff2'), fd)
        self.css_v = hashlib.md5(css.encode()).hexdigest()[:8]
        self.js_v = hashlib.md5(open(os.path.join(B, 'assets', 'site.js'), 'rb').read() + open(os.path.join(B, 'assets', 'chat.js'), 'rb').read()).hexdigest()[:8]

    def ogv(self, rel):
        p = os.path.join(self.out, rel.lstrip('/'))
        return hashlib.md5(open(p, 'rb').read()).hexdigest()[:8] if os.path.exists(p) else '1'

    def banners(self):
        n, c = self.n, self.c
        ph = lambda name: next((os.path.join(B, 'photos', self.key, name + e) for e in ('.png', '.webp') if os.path.exists(os.path.join(B, 'photos', self.key, name + e))), None)
        a, b, _ = n['h1']
        lg = os.path.join(B, 'brand', f'{self.key}-logo.png')
        og.banner(os.path.join(self.out, 'og.png'), lg, '', a, b, n['tagline'], self.col, ph('hero'))
        for s in c['services']:
            og.banner(os.path.join(self.out, 'og', s['slug'] + '.png'), lg, '', s['name'], 'в Алматы', s['short'].replace('\u2011', '-'), self.col, ph(s['slug']))
        og.icons_from(self.out, os.path.join(B, 'brand', 'icon-aleke.png'))
        self.logo_w, self.logo_h = og.logo_files(self.out, os.path.join(B, 'brand', f'{self.key}-logo'))

    def build(self):
        keep = ()
        if os.path.isdir(self.out):
            for x in os.listdir(self.out):
                if x not in keep:
                    p = os.path.join(self.out, x)
                    shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
        os.makedirs(os.path.join(self.out, 'api'), exist_ok=True)
        self.titles = {}
        self.img = process_photos(self.key, self.out)
        self.banners()
        self.assets()
        self.home()
        self.services_index()
        for s in self.c['services']:
            self.service(s)
        self.districts_index()
        for d in DISTRICTS:
            self.district(d)
        self.articles_index()
        for a in self.c['articles']:
            self.article(a)
        self.contacts()
        self.policy()
        self.not_found()
        self.meta()
        print(self.key, len(self.pages), 'pages,', len(self.img), 'photos')


if __name__ == '__main__':
    import stats_gen
    built = []
    for k in SITES:
        st = Site(k); st.build(); built.append(st)
    # названия страниц всех сайтов — для панели статистики (общая на все сайты)
    pages = {st.key: st.titles for st in built}
    pages['main'] = {'/': 'Главная aleke.kz'}
    json.dump(pages, open(os.path.join(B, '.pages.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    for st in built:
        stats_gen.install(st.out, st.key)
