import pymupdf as fitz, sys
from PIL import Image
sys.path.insert(0,'ink'); from tips import TIPS
d=fitz.open('ink/orig.pdf')
pages=[int(x) for x in open('ink/pages_recipes.txt').read().split()]
FOOT=600; X0, X1 = 56, 385
BODY=fitz.Font(fontfile='fonts/EBG-Regular.ttf')
GREY=(0.942,0.942,0.942)
def wrap(text, width, size):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if BODY.text_length(t, size)<=width: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
log=[]
for p in pages:
    pg=d[p-1]
    spans=[s for b in pg.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans'] if s['text'].strip()]
    tb=max(s['bbox'][3] for s in spans if 55<s['bbox'][1]<FOOT)
    drs=pg.get_drawings(); cb=tb
    for x in drs:
        if x['rect'].y0 < tb+4 and x['rect'].y1 < FOOT: cb=max(cb,x['rect'].y1)
    old=[x['rect'] for x in drs if x['rect'].y0 > cb+6 and x['rect'].y1 < FOOT+8]
    if old:
        r=fitz.Rect(old[0])
        for q in old[1:]: r|=q
        pg.add_redact_annot(r+(-2,-2,2,2), fill=False)
        pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED, text=fitz.PDF_REDACT_TEXT_NONE)
    free=FOOT-(cb+18)
    img=f'ink/fingj/{p}.jpg'; w,h=Image.open(img).size; ar=w/h
    tip=TIPS.get(p); side=False
    if tip:
        pg.insert_font(fontname='ebg', fontfile='fonts/EBG-Regular.ttf')
        pg.insert_font(fontname='jost', fontfile='fonts/Jost-Medium.ttf')
        size=9.4; lead=size*1.32
        lines=wrap(tip, X1-X0-22, size); bh=16+12+len(lines)*lead+6
        side = (free-bh-12) < 100
        bx0, bx1 = (X0, 236) if side else (X0, X1)
        if side:
            size=8.9; lead=size*1.32
            lines=wrap(tip, bx1-bx0-22, size); bh=16+12+len(lines)*lead+6
        by0=cb+18
        pg.draw_rect(fitz.Rect(bx0,by0,bx1,by0+bh), color=None, fill=GREY, width=0)
        pg.draw_line((bx0, by0), (bx0, by0+bh), color=(0.42,0.42,0.42), width=1.2)
        pg.insert_text((bx0+11, by0+16), 'E L   C O N S E J O   D E L   C H E F', fontname='jost', fontsize=6.4, color=(0.42,0.42,0.42))
        for i,l in enumerate(lines):
            pg.insert_text((bx0+11, by0+30+i*lead), l, fontname='ebg', fontsize=size, color=(0.122,0.122,0.122))
        if side:
            ax0, ax1, ay0, ay1 = 248, X1, cb+18, FOOT
        else:
            ax0, ax1, ay0, ay1 = X0, X1, by0+bh+12, FOOT
    else:
        ax0, ax1, ay0, ay1 = X0, X1, cb+22, FOOT
    ih=min(215, ay1-ay0-6); iw=min(ax1-ax0, ih*ar, 300); ih=iw/ar
    x0=(ax0+ax1-iw)/2; y0=ay0+(ay1-ay0-ih)/2
    pg.insert_image(fitz.Rect(x0,y0,x0+iw,y0+ih), filename=img)
    log.append((p, round(free), ('side' if side else 'tip') if tip else '-', round(iw), round(ih)))
d.save('ink/final.pdf', garbage=3, deflate=True)
for l in log: print(l)
