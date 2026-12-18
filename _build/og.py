# Баннеры для мессенджеров и соцсетей (og:image 1200×630) и иконки — в стиле сайтов Aleke.
# Крупный текст, минимум деталей, без контактов: в чате превью маленькое.
import os
from PIL import Image, ImageDraw, ImageFont

T = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ttf')
W, H = 1200, 630
INK = (11, 11, 12)
MU = (94, 96, 102)


def _rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def _font(name, size):
    return ImageFont.truetype(os.path.join(T, f'{name}.ttf'), size)


def _wrap(d, text, font, maxw):
    import re
    text = re.sub(r'(?<![\w-])([А-Яа-яЁё]{1,2}) ', '\\1\u00a0', text)
    words, lines, cur = text.split(' '), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return [l.replace('\u00a0', ' ') for l in lines]


def _city(im, x0, y0, w, h, acc, tint):
    """Силуэт города, как на сайте (viewBox 800×300)."""
    d = ImageDraw.Draw(im)
    sx, sy = w / 800, h / 300
    P = lambda pts: [(x0 + x * sx, y0 + y * sy) for x, y in pts]
    d.polygon(P([(0, 230), (70, 170), (120, 195), (190, 110), (250, 160), (300, 125), (360, 175), (430, 95), (500, 150), (560, 115), (630, 170), (700, 130), (800, 190), (800, 300), (0, 300)]), fill=tint)
    d.polygon(P([(430, 95), (452, 118), (440, 116), (462, 140), (445, 136), (470, 160), (430, 140), (392, 160), (416, 136), (400, 140), (420, 116), (408, 118)]), fill=(255, 255, 255))
    rects = [(20, 214, 74, 300), (42, 200, 60, 214), (80, 180, 110, 300), (116, 236, 142, 300), (148, 150, 158, 300), (650, 226, 674, 300), (680, 168, 720, 300), (726, 200, 756, 300), (762, 240, 788, 300)]
    for a, b, c, e in rects:
        d.rectangle(P([(a, b), (c, e)]), fill=acc)
    d.polygon(P([(151, 150), (151, 90), (155, 90), (158, 150)]), fill=acc)
    cx, cy = x0 + 153 * sx, y0 + 108 * sy
    d.ellipse((cx - 9 * sx, cy - 9 * sy, cx + 9 * sx, cy + 9 * sy), fill=acc)
    d.polygon(P([(680, 168), (700, 150), (720, 168)]), fill=acc)
    for wx, wy in [(84, 186), (98, 186), (84, 202), (98, 202), (84, 218), (98, 218), (690, 178), (704, 178), (690, 194), (704, 194), (690, 210), (704, 210)]:
        d.rectangle(P([(wx, wy), (wx + 6, wy + 8)]), fill=(255, 255, 255))


def _wave(d, x, y, w, color, amp=7, step=34, width=6):
    import math
    pts = [(x + i, y + amp * math.sin(i / step * 2 * math.pi)) for i in range(0, int(w) + 1, 2)]
    d.line(pts, fill=color, width=width, joint='curve')


def banner(path, logo, tagline, title, em, sub, col, photo=None):
    """title — основная строка, em — акцентная строка с волной (например «в Алматы»)."""
    acc, text, tint = _rgb(col['acc']), _rgb(col['text']), _rgb(col['tint'])
    im = Image.new('RGB', (W, H), (255, 255, 255))
    d = ImageDraw.Draw(im)
    # правая часть: силуэт города и фото
    right = 600 if photo else 640
    cw = W - right + 40
    ch = cw * 300 / 800
    _city(im, right - 40, H - ch, cw, ch, acc, tint)
    if photo and os.path.exists(photo):
        ph = Image.open(photo).convert('RGBA')
        bb = ph.getchannel('A').point(lambda v: 255 if v > 8 else 0).getbbox()
        if bb:
            ph = ph.crop(bb)
        bw, bh = W - right - 20, 440
        k = min(bw / ph.width, bh / ph.height)
        ph = ph.resize((max(1, int(ph.width * k)), max(1, int(ph.height * k))), Image.LANCZOS)
        sh = Image.new('RGBA', ph.size, (0, 0, 0, 0))
        sh.putalpha(ph.getchannel('A').point(lambda v: int(v * .22)))
        from PIL import ImageFilter
        sh = sh.filter(ImageFilter.GaussianBlur(14))
        px, py = right + (bw - ph.width) // 2 + 10, H - 40 - ph.height
        im.paste((0, 0, 0), (px, py + 16), sh)
        im.paste(ph, (px, py), ph)
        d = ImageDraw.Draw(im)
    # логотип: файл (PNG на прозрачном фоне) или текст (имя, акцент)
    if isinstance(logo, str):
        lg = Image.open(logo).convert('RGBA')
        k = 88 / lg.height  # единая высота логотипа на всех баннерах
        lg = lg.resize((int(lg.width * k), 88), Image.LANCZOS)
        im.paste(lg, (56, 38), lg)
        d = ImageDraw.Draw(im)
    else:
        fl = _font('mont-800', 30)
        a, b = logo
        d.text((64, 52), a, font=fl, fill=INK)
        d.text((64 + d.textlength(a + ' ', font=fl), 52), b, font=fl, fill=text)
    # заголовок: подбираем размер, чтобы влез в 2–3 строки
    maxw = right - 64 - 40
    sf = _font('golos-400', 32)
    sub_lines = _wrap(d, sub, sf, maxw)[:2] if sub else []
    top = 176  # заголовок всегда ниже логотипа с запасом
    for size in (100, 92, 84, 76, 68, 60, 54):
        f = _font('mont-800', size)
        lines = _wrap(d, title, f, maxw)
        lh = int(size * 1.08)
        block = lh * (len(lines) + (1 if em else 0)) + (int(size * .3) if em else 0) + (26 + 42 * len(sub_lines) if sub_lines else 0)
        if len(lines) <= (2 if em else 3) and max(d.textlength(x, font=f) for x in lines + [em or '']) <= maxw and block <= H - 44 - top:
            break
    y = max(top, top + (H - 44 - top - block) // 2)
    for ln in lines:
        d.text((64, y), ln, font=f, fill=INK); y += lh
    if em:
        d.text((64, y), em, font=f, fill=text)
        bot = d.textbbox((64, y), em, font=f)[3]
        _wave(d, 64, bot + size * .16, d.textlength(em, font=f), text, amp=max(4, size // 14), step=size * .38, width=max(4, size // 16))
        y += lh + int(size * .3)
    if sub_lines:
        y += 24
        for ln in sub_lines:
            d.text((64, y), ln, font=sf, fill=MU); y += 42
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.save(path, 'PNG')


def icons(out, letter, col):
    acc, ink = _rgb(col['acc']), _rgb(col['ink'])
    for S in (192, 512):
        im = Image.new('RGB', (S, S), acc)
        d = ImageDraw.Draw(im)
        f = _font('mont-800', int(S * .58))
        bb = d.textbbox((0, 0), letter, font=f)
        d.text(((S - (bb[2] - bb[0])) / 2 - bb[0], (S - (bb[3] - bb[1])) / 2 - bb[1]), letter, font=f, fill=ink)
        im.save(os.path.join(out, f'icon-{S}.png'))
    with open(os.path.join(out, 'favicon.svg'), 'w') as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{col["acc"]}"/>'
                 f'<text x="32" y="45" font-family="Montserrat,Arial,sans-serif" font-weight="800" font-size="38" text-anchor="middle" fill="{col["ink"]}">{letter}</text></svg>')


def icons_from(out, src):
    """Иконки сайта из квадратной картинки: favicon.ico, PNG для браузера, iPhone и приложения."""
    im = Image.open(src).convert('RGBA')
    for S, name in ((192, 'icon-192.png'), (512, 'icon-512.png'), (180, 'apple-touch-icon.png'), (32, 'favicon-32.png')):
        im.resize((S, S), Image.LANCZOS).convert('RGB').save(os.path.join(out, name))
    im.convert('RGB').save(os.path.join(out, 'favicon.ico'), sizes=[(16, 16), (32, 32), (48, 48)])


def logo_files(out, base, h=112):
    """Логотип для сайта: тёмный (шапка) и светлый (подвал), WebP и PNG в 2x от высоты показа 56px."""
    w = 0
    for v in ('', '-white'):
        lg = Image.open(f'{base}{v}.png').convert('RGBA')
        lg = lg.resize((round(lg.width * h / lg.height), h), Image.LANCZOS)
        lg.save(os.path.join(out, f'logo{v}.webp'), 'WEBP', quality=90, method=6)
        lg.save(os.path.join(out, f'logo{v}.png'))
        w = lg.width
    return round(w / 2), h // 2
