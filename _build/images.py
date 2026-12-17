# Иконки, favicon и og-картинки для трёх сайтов (запускается один раз)
import os
from PIL import Image, ImageDraw, ImageFont
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T=os.path.join(os.path.dirname(__file__),'ttf')
CFG={
 'santexnik':dict(bg=(10,111,181),fg=(255,255,255),bg2=(245,248,251),ink=(11,34,57),letter='С',font='onest',title='Сантехник\nв Алматы',sub='Все виды сантехнических работ'),
 'elektrik':dict(bg=(255,210,31),fg=(17,19,21),bg2=(17,19,21),ink=(244,245,246),letter='Э',font='unbounded',title='Электрик\nв Алматы',sub='Все виды электромонтажных работ'),
 'perevozki':dict(bg=(196,86,30),fg=(255,255,255),bg2=(42,33,27),ink=(251,248,243),letter='П',font='oswald',title='Сыпучие материалы\nв Алматы',sub='Песок, щебень, отсев, ПГС, грунт с доставкой'),
}
W={'onest':'800','unbounded':'700','oswald':'700'}
for k,c in CFG.items():
    out=os.path.join(ROOT,k); os.makedirs(out,exist_ok=True)
    fc=os.path.join(T,f"{c['font']}-cyrillic-{W[c['font']]}.ttf"); fl=os.path.join(T,f"{c['font']}-latin-{W[c['font']]}.ttf")
    body=os.path.join(T,'golos-text-cyrillic-400.ttf')
    for S in (192,512):
        im=Image.new('RGB',(S,S),c['bg']); d=ImageDraw.Draw(im)
        f=ImageFont.truetype(fc,int(S*.6)); bb=d.textbbox((0,0),c['letter'],font=f)
        d.text(((S-(bb[2]-bb[0]))/2-bb[0],(S-(bb[3]-bb[1]))/2-bb[1]),c['letter'],font=f,fill=c['fg'])
        im.save(os.path.join(out,f'icon-{S}.png'),optimize=True)
    hexbg='#%02x%02x%02x'%c['bg']; hexfg='#%02x%02x%02x'%c['fg']
    open(os.path.join(out,'favicon.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="{hexbg}"/><text x="32" y="45" font-family="Arial,sans-serif" font-weight="800" font-size="38" text-anchor="middle" fill="{hexfg}">{c["letter"]}</text></svg>')
    og=Image.new('RGB',(1200,630),c['bg2']); d=ImageDraw.Draw(og)
    d.rectangle((0,0,1200,14),fill=c['bg'])
    f=ImageFont.truetype(fc,92 if k!='perevozki' else 84); y=150
    for line in c['title'].split('\n'):
        d.text((80,y),line.upper() if k=='perevozki' else line,font=f,fill=c['ink']); y+=112
    fs=ImageFont.truetype(body,38); d.text((80,y+28),c['sub'],font=fs,fill=c['ink'])
    fp=ImageFont.truetype(fc,44); d.text((80,520),'+7 701 503 10 54',font=fp,fill=c['bg'] if k!='elektrik' else c['bg'])
    fb=ImageFont.truetype(fl,40); d.text((1120-d.textlength('ALEKE',font=fb),528),'ALEKE',font=fb,fill=c['ink'])
    og.save(os.path.join(out,'og.png'),optimize=True)
print('ok')
