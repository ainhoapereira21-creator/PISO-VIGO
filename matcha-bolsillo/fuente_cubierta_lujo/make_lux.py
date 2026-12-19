"""Cubierta «lujo femenino» de El ritual del té matcha. Unidades: centésimas de pulgada."""
import sys
BGFILE = sys.argv[1] if len(sys.argv) > 1 else 'blush.jpg'
OUT = sys.argv[2] if len(sys.argv) > 2 else 'cubierta.html'
PAGES = 118
SPINE = round(PAGES * 0.002252 * 100, 3)
BLEED = 12.5; TW, TH = 600, 900
W = BLEED*2 + TW*2 + SPINE; H = BLEED*2 + TH
SP0 = BLEED + TW; FR0 = SP0 + SPINE
FCX = FR0 + TW/2; BCX = BLEED + TW/2
GREEN = '#2c4430'; GREEN2 = '#4d6a4f'
fonts = ''.join(f"@font-face{{font-family:'{n}';src:url('{f}')}}" for n, f in [
    ('CGS','CG-SemiBold.ttf'),('CGM','CG-Medium.ttf'),('CGI','CG-MediumItalic.ttf'),('CGIr','CG-Italic.ttf'),
    ('JostM','Jost-Medium.ttf'),('JostR','Jost-Regular.ttf'),('EBG','EBG-Regular.ttf'),('NSJP','NSJP-sub.ttf')])
s = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W/100}in" height="{H/100}in" viewBox="0 0 {W} {H}">',
     '''<defs><linearGradient id="gold" x1="0" y1="0" x2="1" y2="1">
<stop offset="0" stop-color="#7d5c2c"/><stop offset=".35" stop-color="#b8945a"/><stop offset=".55" stop-color="#dcc38c"/>
<stop offset=".75" stop-color="#a8844c"/><stop offset="1" stop-color="#7a5a2c"/></linearGradient>
<linearGradient id="goldh" x1="0" y1="0" x2="1" y2="0" gradientUnits="objectBoundingBox">
<stop offset="0" stop-color="#8a6834"/><stop offset=".5" stop-color="#cfb07a"/><stop offset="1" stop-color="#8a6834"/></linearGradient>
<filter id="soft" x="-5%" y="-5%" width="110%" height="110%"><feDropShadow dx="0" dy="3" stdDeviation="5" flood-color="#5a3e36" flood-opacity=".16"/></filter>
</defs>''',
     f'<rect width="{W}" height="{H}" fill="#efe6d6"/><image href="{BGFILE}" x="0" y="0" width="{W}" height="{H}" preserveAspectRatio="none"/>']
G = '#a3804a'
# ---------- PORTADA ----------
m = 34  # marco
x0, y0, x1, y1 = FR0+m, BLEED+m, FR0+TW-m, BLEED+TH-m
s.append(f'<rect x="{x0}" y="{y0}" width="{x1-x0}" height="{y1-y0}" fill="none" stroke="{G}" stroke-width="1.6"/>')
s.append(f'<rect x="{x0+6}" y="{y0+6}" width="{x1-x0-12}" height="{y1-y0-12}" fill="none" stroke="{G}" stroke-width=".6"/>')
# esquinas: pequeño rombo
for cx, cy in [(x0, y0), (x1, y0), (x0, y1), (x1, y1)]:
    s.append(f'<rect x="{cx-4}" y="{cy-4}" width="8" height="8" transform="rotate(45 {cx} {cy})" fill="{G}"/>')
s.append(f'<text x="{FCX}" y="{BLEED+96}" text-anchor="middle" font-family="JostM" font-size="10.5" letter-spacing="4.6" fill="{GREEN2}">LATTES · POSTRES · CÓCTELES · BRUNCH</text>')
s.append(f'<text x="{FCX}" y="{BLEED+172}" text-anchor="middle" font-family="CGI" font-size="54" fill="{GREEN}">El ritual del</text>')
s.append(f'<text x="{FCX}" y="{BLEED+272}" text-anchor="middle" font-family="CGM" font-size="112" letter-spacing="1" fill="{GREEN}">té matcha</text>')
yy = BLEED+312
s.append(f'<line x1="{FCX-110}" y1="{yy}" x2="{FCX-34}" y2="{yy}" stroke="#a3804a" stroke-width="1"/>'
         f'<line x1="{FCX+34}" y1="{yy}" x2="{FCX+110}" y2="{yy}" stroke="#a3804a" stroke-width="1"/>')
s.append(f'<text x="{FCX}" y="{yy+10}" text-anchor="middle" font-family="NSJP" font-size="27" letter-spacing="6" fill="{G}">茶道</text>')
s.append(f'<text x="{FCX}" y="{BLEED+366}" text-anchor="middle" font-family="CGIr" font-size="23" fill="{GREEN}">55 recetas y cultura del té verde japonés</text>')
# lámina botánica
ih = 434; iw = ih*1075/1583
s.append(f'<image href="camelia.png" x="{FCX-iw/2+8}" y="{BLEED+380}" width="{iw}" height="{ih}" filter="url(#soft)"/>')
s.append(f'<text x="{FCX}" y="{BLEED+842}" text-anchor="middle" font-family="JostM" font-size="13" letter-spacing="6.5" fill="{GREEN}">AINHOA PEREIRA</text>')
# rama cruzando el lomo (abajo)
rh = 250; rw = rh*1075/1583
s.append(f'<g transform="translate({SP0+SPINE/2},{108}) rotate(-118)"><image href="camelia.png" x="{-rw/2}" y="{-rh/2}" width="{rw}" height="{rh}" filter="url(#soft)"/></g>')
# ---------- LOMO ----------
scx = SP0 + SPINE/2
s.append(f'<text transform="translate({scx+3.4},{H/2}) rotate(-90)" text-anchor="middle" font-family="JostM" font-size="9.5" letter-spacing="2.4" fill="{GREEN}">EL RITUAL DEL TÉ MATCHA   <tspan fill="#a8844c">·</tspan>   AINHOA PEREIRA</text>')
# ---------- CONTRAPORTADA ----------
bx0, by0, bx1, by1 = BLEED+m, BLEED+m, BLEED+TW-m, BLEED+TH-m
s.append(f'<rect x="{bx0}" y="{by0}" width="{bx1-bx0}" height="{by1-by0}" fill="none" stroke="{G}" stroke-width="1.6"/>')
s.append(f'<rect x="{bx0+6}" y="{by0+6}" width="{bx1-bx0-12}" height="{by1-by0-12}" fill="none" stroke="{G}" stroke-width=".6"/>')
for cx, cy in [(bx0, by0), (bx1, by0), (bx0, by1), (bx1, by1)]:
    s.append(f'<rect x="{cx-4}" y="{cy-4}" width="8" height="8" transform="rotate(45 {cx} {cy})" fill="{G}"/>')
fh = 150; fw = fh*1075/1583
s.append(f'<image href="camelia.png" x="{BCX-fw/2+3}" y="{BLEED+62}" width="{fw}" height="{fh}" filter="url(#soft)"/>')
s.append(f'<text x="{BCX}" y="{BLEED+262}" text-anchor="middle" font-family="CGI" font-size="36" fill="{GREEN}">De Uji a tu mesa.</text>')
s.append(f'<line x1="{BCX-50}" y1="{BLEED+280}" x2="{BCX+50}" y2="{BLEED+280}" stroke="#a3804a" stroke-width="1"/>')
body = ['De las colinas de Uji a una cocina frente al Atlántico:',
        'un libro para conocer el matcha, prepararlo bien',
        'y llevarlo a tu mesa.', '',
        'Cómo elegir un buen matcha y guardarlo, a qué temperatura',
        'va el agua y cómo batirlo sin grumos. El ritual del primer',
        'cuenco, la cultura del matcha de Tokio a la barra del barrio',
        'y lo que de verdad se sabe sobre la cafeína.', '',
        'Y 55 recetas paso a paso, con consejos de chef para que',
        'te salgan a la primera: lattes, cócteles con y sin alcohol,',
        'postres, brunch, mesa salada y una bandeja de Navidad en verde.']
y = BLEED+316
for ln in body:
    if ln: s.append(f'<text x="{BCX}" y="{y}" text-anchor="middle" font-family="EBG" font-size="14" fill="{GREEN}">{ln}</text>')
    y += 20 if ln else 11
y += 22
items = ['Cultura, territorio y cata', 'El ritual del primer cuenco, paso a paso', '55 recetas con el consejo del chef',
         'Rituales de belleza con matcha', 'Cuaderno de cata y página de dedicatoria']
for it in items:
    s.append(f'<text x="{BCX}" y="{y}" text-anchor="middle" font-family="JostR" font-size="11" letter-spacing="1.6" fill="{GREEN2}">{it.upper()}</text>')
    y += 21
s.append(f'<text x="{BCX}" y="{y+24}" text-anchor="middle" font-family="CGI" font-size="19" fill="#9a7444">Un regalo para quien ya lo ama y para quien quiere empezar.</text>')
s.append('</svg>')
open(OUT, 'w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{fonts}@page{{size:{W/100}in {H/100}in;margin:0}}html,body{{margin:0}}svg{{display:block}}</style></head><body>{"".join(s)}</body></html>')
print(W/100, H/100, SPINE/100, 'texto termina en', y+24)
