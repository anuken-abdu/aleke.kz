"""Бот отчётов и панель статистики Aleke: копирует код в папку сайта.

Один бот и одна база на все сайты. В каждый сайт кладутся:
api/_site.js (какой это сайт), api/_stats.js, _device.js, _extra.js, hit.js, stats.js, tg.js,
stats/index.html (панель с вкладками сайтов), bot-avatar.png.
Названия страниц для панели собирает build.py в _build/.pages.json.
"""
import os, json, shutil
from PIL import Image

B = os.path.dirname(os.path.abspath(__file__))
API = ['_stats.js', '_device.js', '_extra.js', 'hit.js', 'stats.js', 'tg.js']


def emblem_right(lg):
    """Правый край знака «А»: первый пустой столбец после четверти ширины (дальше идёт черта и надпись)."""
    a = lg.getchannel('A').point(lambda v: 255 if v > 20 else 0)
    px = a.load()
    for x in range(lg.width // 4, lg.width):
        if not any(px[x, y] for y in range(lg.height)):
            return x
    return int(lg.width * .34)


def avatar(path):
    """Аватарка бота: красная «А» из логотипа на белом, Telegram сам обрежет по кругу."""
    lg = Image.open(os.path.join(B, 'brand', 'hub-logo.png')).convert('RGBA')
    em = lg.crop((0, 0, emblem_right(lg), lg.height))
    em = em.crop(em.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox())
    S = 640
    k = S * .62 / max(em.width, em.height)
    em = em.resize((round(em.width * k), round(em.height * k)), Image.LANCZOS)
    cv = Image.new('RGBA', (S, S), (255, 255, 255, 255))
    cv.alpha_composite(em, ((S - em.width) // 2, (S - em.height) // 2 + 6))
    cv.convert('RGB').save(path)


def install(out, key):
    os.makedirs(os.path.join(out, 'api'), exist_ok=True)
    for f in API:
        shutil.copy(os.path.join(B, 'api', f), os.path.join(out, 'api', f))
    with open(os.path.join(out, 'api', '_site.js'), 'w', encoding='utf-8') as f:
        f.write(f'// Сгенерировано _build/stats_gen.py: какой это сайт Aleke\nexport const SITE = "{key}";\n')
    pj = os.path.join(out, 'package.json')
    if not os.path.exists(pj):
        with open(pj, 'w', encoding='utf-8') as f:
            json.dump({'name': 'aleke-' + key, 'private': True, 'type': 'module'}, f, indent=2)
    pages = {}
    pf = os.path.join(B, '.pages.json')
    if os.path.exists(pf):
        pages = json.load(open(pf, encoding='utf-8'))
    pages.setdefault('main', {'/': 'Главная'})
    html = open(os.path.join(B, 'stats.html'), encoding='utf-8').read().replace('/*PAGES*/{}', json.dumps(pages, ensure_ascii=False))
    os.makedirs(os.path.join(out, 'stats'), exist_ok=True)
    with open(os.path.join(out, 'stats', 'index.html'), 'w', encoding='utf-8') as f:
        f.write(html)
    lw = Image.open(os.path.join(B, 'brand', 'hub-logo-white.png')).convert('RGBA')
    lw = lw.resize((round(lw.width * 80 / lw.height), 80), Image.LANCZOS)
    lw.save(os.path.join(out, 'stats', 'logo-white.webp'), 'WEBP', quality=90)
    avatar(os.path.join(out, 'bot-avatar.png'))
