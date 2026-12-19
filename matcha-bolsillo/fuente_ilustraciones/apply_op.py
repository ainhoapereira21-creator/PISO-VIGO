import pymupdf as fitz
from PIL import Image
d=fitz.open('ink/final.pdf')
BG=(0.24827954173088074, 0.24831005930900574, 0.24827954173088074)
for p in [11,17,25,31,33,47,53,61,79,95]:
    pg=d[p-1]
    dr=pg.get_drawings()
    ic=[x['rect'] for x in dr if x['rect'].width<400 and x['rect'].y0>440]
    r=ic[0]
    for q in ic[1:]: r|=q
    pg.draw_rect(r+(-6,-6,6,6), color=None, fill=BG, width=0, overlay=True)
    tb=max(b[3] for b in pg.get_text('blocks') if b[4].strip() and b[1]<600)
    top=max(tb+45, 425); bot=612
    img=f'ink/opw/{p}.png'
    w,h=Image.open(img).size; ar=w/h
    ih=bot-top; iw=min(250, ih*ar); ih=iw/ar
    y0=top+(bot-top-ih)/2; x0=(441-iw)/2
    pg.insert_image(fitz.Rect(x0,y0,x0+iw,y0+ih), filename=img)
    print(p, round(top), round(iw), round(ih))
d.save('ink/final2.pdf', garbage=3, deflate=True)
