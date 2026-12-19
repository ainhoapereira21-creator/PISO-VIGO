import pymupdf as fitz, sys
from PIL import Image
SRC='/home/user/PISO-VIGO/matcha-bolsillo/1_INTERIOR_El_ritual_del_te_matcha_6x9_BN_118pag.pdf'
OUT=sys.argv[1]
pages=[int(x) for x in open('ink/pages.txt').read().split()]
d=fitz.open(SRC)
JOST='fonts/Jost-Medium.ttf'
FOOT=600
log=[]
for p in pages:
    pg=d[p-1]
    spans=[s for b in pg.get_text('dict')['blocks'] if b['type']==0 for l in b['lines'] for s in l['spans'] if s['text'].strip()]
    body=[s for s in spans if 55<s['bbox'][1]<FOOT]
    tb=max(s['bbox'][3] for s in body)
    drs=pg.get_drawings()
    cb=tb
    for x in drs:
        if x['rect'].y0 < tb+4 and x['rect'].y1 < FOOT: cb=max(cb,x['rect'].y1)
    old=[x['rect'] for x in drs if x['rect'].y0 > cb+6 and x['rect'].y1 < FOOT+8]
    if old:
        r=fitz.Rect(old[0])
        for q in old[1:]: r|=q
        pg.add_redact_annot(r+(-2,-2,2,2), fill=False)
        pg.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED, text=fitz.PDF_REDACT_TEXT_NONE)
    top=cb+22; free=FOOT-top
    img=f'ink/fing2/{p}.png'
    w,h=Image.open(img).size; ar=w/h
    notes = False
    ih=min(215, free-6)
    iw=min(300, ih*ar); ih=iw/ar
    yslot=FOOT-(80 if notes else 0)
    y0=top+(yslot-top-ih)/2
    x0=(441-iw)/2
    pg.insert_image(fitz.Rect(x0,y0,x0+iw,y0+ih), filename=img)
    if notes:
        ny=FOOT-64
        pg.insert_font(fontname='jost', fontfile=JOST)
        lab='M I S   N O T A S'
        pg.insert_text((56,ny), lab, fontname='jost', fontsize=6.6, color=(0.42,0.42,0.42))
        for k in range(3):
            yy=ny+16+k*18
            pg.draw_line((56,yy),(385,yy), color=(0.72,0.72,0.72), width=0.5, dashes='[1 2.2] 0')
    log.append((p,round(cb),round(free),notes,round(iw),round(ih)))
d.save(OUT, garbage=3, deflate=True)
for l in log: print(l)
