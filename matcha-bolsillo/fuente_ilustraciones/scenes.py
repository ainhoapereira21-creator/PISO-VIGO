import math
from ink import *
from obj import *

B = 410  # ground line


def bg_enso(cx=300, cy=250, r=150):
    return enso(cx, cy, r, 0.55, 30)


def bg_moon(cx=330, cy=200, r=120):
    return moon(cx, cy, r, 0.22)


def bg_swash(y=260):
    return swash(90, y, 420, 0.5, 60)


def bg_bamboo(x=470):
    return bamboo_leaves(x, B, 1.3)


def bg_pine():
    if R.random() < 0.5:
        return drybrush([(60, 70), (220, 100), (330, 90)], 14, 10, 0.6, 0.5) + snow_pine(120, 120, 120) + snow_pine(240, 98, 90)
    return drybrush([(560, 60), (420, 96), (300, 92)], 14, 10, 0.6, 0.5) + snow_pine(400, 130, 110) + snow_pine(300, 104, 80)


def bg_camellia():
    x = R.choice([470, 500, 120])
    return sprig(x, 300, R.uniform(-118, -96) if x > 300 else R.uniform(-84, -66), R.uniform(150, 185), 5, flower=True)


# ---------- extra food objects ----------
def cookie(x, y, r=40, chunks='white', tilt=0.42):
    o = wash_ellipse(x, y, r, r * tilt, 0.32, 0.55) + ellipse(x, y, r, r * tilt, 4.5)
    o += arc(x, y + 6, r, r * tilt, 10, 170, 3, op=0.8)
    for _ in range(5):
        cx, cy = x + R.uniform(-r * 0.6, r * 0.6), y + R.uniform(-r * tilt * 0.5, r * tilt * 0.5)
        if chunks == 'white':
            o += stroke([(cx - 5, cy - 3), (cx + 5, cy - 4), (cx + 4, cy + 4), (cx - 4, cy + 3), (cx - 5, cy - 3)], 1.6, ink='#ffffff', op=0, filt=None)
            o += f'<rect x="{cx-5:.1f}" y="{cy-4:.1f}" width="10" height="7" rx="2" fill="#ffffff" stroke="#111" stroke-width="1.6" transform="rotate({R.uniform(-30,30):.0f} {cx:.1f} {cy:.1f})"/>'
        else:
            o += pistachio(cx, cy, 7, R.uniform(-40, 40))
    return o


def cake_slice(x, y, w=150, h=80, layers=(), top=0.3, burnt=False, depth=60):
    """Wedge of cake seen 3/4: front face rectangle with layers, top triangle."""
    o = ''
    fx0, fx1 = x - w / 2, x + w / 2
    ty = y - h
    tip = (x + w * 0.15, ty - depth)
    o += wash(poly([(fx0, ty), (fx1, ty), tip]), 0.85 if burnt else top, 0.7 if burnt else 0.55)
    lo = 0
    for frac, g in layers:
        o += wash(poly([(fx0, y - h * lo), (fx1, y - h * lo), (fx1, y - h * frac), (fx0, y - h * frac)]), g, 0.6)
        if frac < 1:
            o += line((fx0 + 3, y - h * frac), (fx1 - 3, y - h * frac), 1.4, op=0.6)
        lo = frac
    if burnt:
        o += drybrush([(fx0, ty + 4), (fx1, ty + 2)], 10, 8, 0.9, 0.7)
    o += stroke([(fx0, ty), (fx0, y)], 4) + stroke([(fx1, ty), (fx1, y)], 4) + line((fx0, y), (fx1, y), 4)
    o += stroke([(fx0, ty), (fx1, ty)], 3.6) + stroke([(fx0, ty), tip], 3.2) + stroke([(fx1, ty), tip], 3.2)
    o += stroke([tip, (tip[0], tip[1] + h * 0.6)], 2, op=0.5)
    return o


def round_cake(cx, base, rx=120, h=90, top_grey=0.3, crumb=True, slice_gap=True):
    ry = rx * 0.28; ty = base - h
    o = wash(poly([(cx - rx, ty), (cx + rx, ty), (cx + rx, base), (cx - rx, base)]), 0.12, 0.5)
    o += wash_ellipse(cx, ty, rx - 4, ry - 3, top_grey, 0.6)
    o += stroke([(cx - rx, ty), (cx - rx + 1, base)], 4.5) + stroke([(cx + rx, ty), (cx + rx - 1, base)], 4.5)
    o += arc(cx, base, rx, ry, 5, 175, 4.2) + ellipse(cx, ty, rx, ry, 3.6)
    if crumb:
        o += dots(cx, base - h / 2, rx * 0.85, h * 0.35, 40, r=(0.6, 1.4), grey=0.7, op=0.7)
    return o


def mochi(x, y, r=34, cut=False):
    o = wash_ellipse(x, y - r * 0.5, r, r * 0.7, 0.12, 0.5) + dots(x, y - r * 0.6, r * 0.6, r * 0.4, 10, r=(0.6, 1), grey=0.3)
    o += stroke([(x - r, y - 2), (x - r * 0.9, y - r * 0.9), (x, y - r * 1.25), (x + r * 0.9, y - r * 0.9), (x + r, y - 2)], 4.2, t0=0.1, t1=0.1)
    o += arc(x, y - 2, r, 6, 0, 180, 3)
    if cut:
        o += wash_ellipse(x, y - r * 0.45, r * 0.5, r * 0.4, 0.85, 0.8) + ellipse(x, y - r * 0.45, r * 0.55, r * 0.45, 2)
    return o


def scoop(x, y, r=42):
    o = wash_ellipse(x, y, r, r * 0.8, 0.35, 0.55)
    pts = [(x - r, y + 8)] + [(x + r * math.cos(a), y - r * 0.85 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)][1:-1] + [(x + r, y + 8)]
    o += stroke(pts, 4.5)
    o += stroke([(x - r, y + 8), (x - r * 0.5, y + 14), (x - r * 0.1, y + 6), (x + r * 0.4, y + 15), (x + r, y + 8)], 3, op=0.85)
    return o


def croissant(x, y, s=1.0):
    o = ''
    segs = [(-70, 18, 20), (-38, 6, 30), (0, 0, 38), (38, 6, 30), (70, 18, 20)]
    for dx, dy, r in segs:
        o += wash_ellipse(x + dx * s, y + dy * s, r * s, r * 0.7 * s, 0.35, 0.5)
    for dx, dy, r in segs:
        o += arc(x + dx * s, y + dy * s, r * s, r * 0.75 * s, 190, 350, 4)
    o += stroke([(x - 88 * s, y + 26 * s), (x, y + 30 * s), (x + 88 * s, y + 26 * s)], 4)
    return o


def pancakes(cx, base, n=4, rx=95):
    o = ''
    for i in range(n):
        y = base - i * 20
        o += wash(poly([(cx - rx, y - 16), (cx + rx, y - 16), (cx + rx, y), (cx - rx, y)]), 0.3, 0.5)
        o += stroke([(cx - rx, y - 16), (cx - rx - 3, y - 8), (cx - rx + 4, y), (cx, y + 4), (cx + rx - 4, y), (cx + rx + 3, y - 8), (cx + rx, y - 16)], 3.6)
    ty = base - n * 20 + 4
    o += ellipse(cx, ty, rx, 20, 3.4)
    o += stroke([(cx + 30, ty + 6), (cx + 60, ty + 16), (cx + 66, ty + 34), (cx + 62, ty + 48)], 5, t1=0.3)  # drip
    o += f'<rect x="{cx-16}" y="{ty-18}" width="32" height="18" rx="3" fill="#fff" stroke="#111" stroke-width="2.6" transform="rotate(-6 {cx} {ty})"/>'
    return o


def tray(cx, y, w=420, h=70):
    return stroke([(cx - w / 2, y - h), (cx - w / 2 - 14, y), (cx + w / 2 + 14, y), (cx + w / 2, y - h)], 4, t0=0.05, t1=0.05) + \
        ellipse(cx, y - h, w / 2, 10, 2.2, op=0.6) + line((cx - w / 2 - 14, y + 8), (cx + w / 2 + 14, y + 8), 3.2)


def star_shape(cx, cy, r, rot=-90, fill=0.4):
    pts = []
    for i in range(11):
        rr = r if i % 2 == 0 else r * 0.45
        a = math.radians(rot + i * 36)
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a) * 0.55))
    return wash(poly(pts), fill, 0.55) + stroke(pts, 3.2, t0=0.05, t1=0.05)


def bar(x, y, w=220, h=110, cols=4, rows=3, tilt=0.5):
    """Chocolate bar seen from above at an angle (parallelogram grid)."""
    dx = h * tilt
    P = lambda u, v: (x + u * w + v * dx, y - v * h * 0.55)
    o = wash(poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)]), 0.22, 0.55)
    o += stroke([P(0, 0), P(1, 0), P(1, 1), P(0, 1), P(0, 0)], 4, t0=0.03, t1=0.03)
    for i in range(1, cols):
        o += line(P(i / cols, 0), P(i / cols, 1), 1.4, op=0.6)
    for j in range(1, rows):
        o += line(P(0, j / rows), P(1, j / rows), 1.4, op=0.6)
    return o, P


def petal(x, y, s=12, ang=0):
    return leaf(x, y, ang, s * 1.6, w=s * 1.2, veins=False, fill=0.5)


def tempura_piece(x, y, L=120, ang=-10, shrimp=False):
    a = math.radians(ang)
    pts = [(x + math.cos(a) * L * t, y + math.sin(a) * L * t) for t in np.linspace(0, 1, 6)]
    o = ''
    for p in pts[:-1]:
        o += wash_ellipse(p[0], p[1], 20, 15, 0.25, 0.5)
    o += stroke(pts, 30, t0=0.25, t1=0.25 if not shrimp else 0.05, ink='#ffffff', op=1, filt=None)
    o += stroke([(p[0], p[1] - 15) for p in pts], 3.4, t0=0.3, t1=0.3) + stroke([(p[0], p[1] + 15) for p in pts], 3.4, t0=0.3, t1=0.3)
    for p in pts[1:-1]:
        o += arc(p[0], p[1], 9, 7, 180, 300, 1.5, op=0.7)
    if shrimp:
        e = pts[-1]
        o += stroke([e, (e[0] + 14, e[1] - 14), (e[0] + 24, e[1] - 6)], 4) + stroke([e, (e[0] + 18, e[1] + 6)], 3)
    return o


# ---------- scenes (page -> drawing) ----------
SC = {}


def sc(p):
    def deco(f):
        SC[p] = f
        return f
    return deco


# Ritual
@sc(20)
def usucha():
    return bg_enso(270, 260, 150) + shadow(260, B, 110) + bowl(260, 396, 200, 92, 0.4, foam=True) + chasen(450, B, 125) + chashaku(70, B + 12, 150, -4) + ground(290, B, 230) + seal(520, 300)


@sc(22)
def koicha():
    o = bg_enso(300, 250, 140) + shadow(300, B, 100) + bowl(300, 396, 180, 96, 0.92)
    o += arc(285, 304, 48, 7, 200, 330, 2.2, ink='#ffffff', op=0.9, filt=None)  # glossy highlight on thick tea
    o += stroke([(470, B - 2), (500, B - 6), (540, B - 3)], 6) + leaf(150, B - 4, -150, 70, fill=0.6) + ground(300, B, 230) + seal(520, 290)
    o += f'<ellipse cx="490" cy="{B-12}" rx="40" ry="8" fill="none" stroke="#111" stroke-width="3"/>'  # fukusa-folded cloth hint
    return o


# Cafés y lattes
@sc(34)
def latte_clasico():
    return bg_enso() + shadow(280, B, 90) + mug(280, B - 4, 140, 120, 0.5, art='rosetta') + spoon(430, B - 10, -12, 100) + ground(300, B, 190) + seal(505, 330)


@sc(35)
def latte_helado():
    return bg_enso(300, 230, 150) + glass(290, B, 100, 230, layers=[(0.55, 0.12), (0.85, 0.5)], ice=4, straw=True) + ice_cubes(380, B - 12, 2) + ground(310, B, 160) + seal(480, 320)


@sc(36)
def canela():
    return bg_enso() + shadow(260, B, 85) + mug(260, B - 4, 130, 118, 0.5, art='heart') + cinnamon(370, B - 14, 140, -6) + cinnamon(380, B - 34, 120, -14) + star_anise(355, B - 80, 20) + ground(300, B, 200) + seal(520, 330)


@sc(37)
def fresas():
    return bg_enso(280, 240) + glass(250, B, 96, 220, layers=[(0.28, 0.6), (0.42, 0.12), (0.85, 0.48)], ice=3, straw=True) + strawberry(370, B - 30, 36) + strawberry(425, B - 22, 28) + wedge(480, B - 6, 28, 180, 0.6) + ground(320, B, 170) + seal(490, 320)


@sc(38)
def pistacho_latte():
    o = bg_enso() + shadow(250, B, 85) + mug(250, B - 4, 128, 112, 0.42, art='heart')
    for i in range(7):
        o += pistachio(370 + i * 22 + R.uniform(-6, 6), B - 12 - (i % 2) * 14, 12, R.uniform(-30, 30))
    return o + ground(310, B, 200) + seal(520, 320)


@sc(39)
def vainilla():
    o = bg_enso() + glass(260, B, 110, 170, layers=[(0.65, 0.45)], taper=10)
    o += wash_ellipse(260, B - 175, 52, 22, 0.05, 0.8) + stroke([(208, B - 170), (225, B - 200), (260, B - 210), (295, B - 198), (312, B - 170)], 4)  # vanilla cloud
    o += vanilla(340, B - 14, 170, -4) + vanilla(350, B - 30, 150, -9)
    return o + ground(310, B, 200) + seal(510, 330)


@sc(40)
def coco_lima():
    return bg_enso(280, 240) + glass(230, B, 96, 200, layers=[(0.8, 0.35)], ice=3) + lime_wheel(230, B - 200, 26) + coconut_half(380, B - 8, 52) + wedge(480, B - 6, 22, 180, 0.3) + ground(330, B, 200) + seal(500, 300)


@sc(41)
def choco_blanco():
    o = bg_enso() + shadow(250, B, 90) + mug(250, B - 4, 135, 115, 0.3, art='rosetta')
    o += f'<g transform="rotate(-8 420 {B-30})"><rect x="365" y="{B-55}" width="120" height="44" rx="3" fill="#fff" stroke="#111" stroke-width="3.6"/>'
    o += ''.join(f'<line x1="{365+k*30}" y1="{B-55}" x2="{365+k*30}" y2="{B-11}" stroke="#111" stroke-width="1.4" opacity=".6"/>' for k in range(1, 4)) + '</g>'
    o += dots(420, B - 4, 40, 4, 10, r=(1.5, 3), grey=0.15, op=0.9)
    return o + ground(310, B, 200) + seal(515, 320)


@sc(42)
def ube_espuma():
    return bg_enso(270, 230) + glass(250, B, 100, 220, layers=[(0.55, 0.15), (0.75, 0.5), (0.95, 0.72)], ice=2, straw=True) + ube(400, B - 20, 52) + ground(320, B, 190) + seal(490, 330)


@sc(43)
def arandanos():
    o = bg_enso() + glass(250, B, 100, 200, layers=[(0.3, 0.75), (0.5, 0.12), (0.85, 0.45)], ice=3)
    for i, (dx, dy) in enumerate([(0, 0), (20, -4), (40, 2), (12, -20), (32, -18), (60, -2), (-14, -6)]):
        o += blueberry(370 + dx, B - 10 + dy, 9)
    o += leaf(440, B - 8, -30, 40, fill=0.4)
    return o + ground(320, B, 180) + seal(500, 330)


@sc(44)
def dirty():
    o = bg_enso() + glass(250, B, 104, 220, layers=[(0.45, 0.1), (0.7, 0.45), (0.86, 0.85)], ice=3)
    o += stroke([(380, B - 2), (372, B - 30), (378, B - 60), (440, B - 62), (446, B - 30), (438, B - 2)], 4.2) + ellipse(409, B - 62, 34, 7, 3)  # espresso cup
    o += stroke([(446, B - 50), (466, B - 46), (446, B - 26)], 3.6) + ellipse(410, B, 54, 8, 3)
    o += coffee_bean(480, B - 4, 10, 30) + coffee_bean(500, B - 12, 9, -20)
    return o + ground(330, B, 200) + seal(505, 300)


@sc(45)
def espuma_fresa():
    o = bg_enso() + glass(250, B, 104, 200, layers=[(0.65, 0.45), (0.9, 0.2)], ice=2)
    o += dots(250, B - 182, 40, 8, 24, r=(1, 2.5), grey=0.6)
    o += strawberry(250, B - 216, 26)
    o += wedge(380, B - 6, 26, 180, 0.6) + strawberry(440, B - 20, 24)
    return o + ground(320, B, 190) + seal(500, 320)


# Otras bebidas
@sc(48)
def limonada():
    o = bg_moon(300, 230, 130)
    o += stroke([(200, B), (190, B - 120), (200, B - 200), (190, B - 222)], 5) + stroke([(320, B), (330, B - 120), (322, B - 200), (330, B - 222)], 5)
    o += ellipse(260, B - 222, 70, 12, 3) + stroke([(326, B - 190), (372, B - 180), (372, B - 100), (326, B - 80)], 6)  # jug handle
    o += wash(poly([(198, B - 170), (324, B - 170), (322, B - 6), (202, B - 6)]), 0.3, 0.55)
    o += lime_wheel(240, B - 110, 22) + lime_wheel(285, B - 60, 20) + mint(260, B - 222, 3, 26)
    o += lemon(430, B - 22, 34) + wedge(490, B - 4, 22, 180, 0.25)
    return o + ground(330, B, 200) + seal(520, 300)


@sc(49)
def entrenar():
    o = bg_moon(300, 220, 120)
    o += glass(270, B, 110, 210, layers=[(0.85, 0.35)], ice=4, taper=14, rim=False)
    o += stroke([(206, B - 212), (334, B - 212)], 10, t0=0.05, t1=0.05) + ellipse(270, B - 222, 58, 10, 3)  # lid
    o += stroke([(285, B - 222), (300, B - 300)], 6, t0=0.02, t1=0.05)
    o += line((400, B - 30), (500, B - 30), 6)  # dumbbell
    for x in (390, 400, 500, 510):
        o += stroke([(x, B - 2), (x, B - 58)], 12 if x in (390, 510) else 9, t0=0.1, t1=0.1)
    return o + ground(330, B, 200) + seal(500, 290)


@sc(50)
def fizz():
    return bg_moon(270, 210, 120) + glass(250, B, 96, 230, layers=[(0.85, 0.22)], ice=3, straw=True) + bubbles(250, B - 120, 34, 90, 18) + coconut_half(400, B - 6, 46) + lime_wheel(480, B - 30, 24, tilt=0.9) + ground(340, B, 200) + seal(500, 300)


@sc(51)
def tonic():
    o = bg_moon(280, 220, 125) + glass(260, B, 100, 240, layers=[(0.88, 0.18)], ice=4) + bubbles(260, B - 120, 36, 100, 16)
    o += wash_ellipse(285, B - 150, 30, 30, 0.45, 0.6) + ellipse(285, B - 150, 30, 30, 3) + ellipse(285, B - 150, 24, 24, 1.3, op=0.6)  # grapefruit slice inside
    for i in range(8):
        a = i * math.pi / 4
        o += line((285, B - 150), (285 + math.cos(a) * 22, B - 150 + math.sin(a) * 22), 1.2, op=0.6)
    o += wedge(410, B - 6, 34, 180, 0.45)
    return o + ground(320, B, 180) + seal(500, 300)


# Cócteles
@sc(54)
def gin_sour():
    return bg_moon(310, 180) + stem_glass(290, B, 'coupe', 0.42) + wash_ellipse(290, B - 205, 66, 9, 0.03, 0.95) + dots(290, B - 207, 50, 5, 24, r=(1, 2), grey=0.08) + lemon(440, B - 26, 30) + ground(320, B, 190) + seal(505, 300)


@sc(55)
def spritz():
    o = bg_moon(300, 170) + stem_glass(280, B, 'wine', 0.32, 240) + bubbles(280, B - 160, 30, 40, 14) + ice_cubes(250, B - 175, 2)
    for i in range(14):
        o += dots(420 + R.uniform(-20, 30), B - 150 + R.uniform(-30, 30), 4, 4, 3, r=(1.5, 3), grey=0.85)
    o += stroke([(430, B - 4), (440, B - 80), (430, B - 140)], 2.6) + stroke([(440, B - 80), (465, B - 130)], 2)
    return o + ground(320, B, 190) + seal(510, 290)


@sc(56)
def martini():
    o = bg_moon(300, 190) + stem_glass(290, B, 'martini', 0.4, 230)
    o += stroke([(330, B - 250), (250, B - 180)], 3) + leaf(332, B - 252, -45, 34, fill=0.45)
    o += stroke([(420, B - 2), (414, B - 120)], 4.5) + stroke([(476, B - 2), (482, B - 120)], 4.5) + line((420, B - 2), (476, B - 2), 4)  # shaker body
    o += wash(poly([(422, B - 4), (474, B - 4), (480, B - 118), (416, B - 118)]), 0.1, 0.45)
    o += stroke([(410, B - 122), (486, B - 122)], 6) + stroke([(416, B - 126), (432, B - 176), (464, B - 176), (480, B - 126)], 4)
    o += stroke([(440, B - 178), (440, B - 196), (456, B - 196), (456, B - 178)], 3.6) + line((418, B - 100), (478, B - 100), 1.6, op=0.5)
    return o + ground(330, B, 200) + seal(510, 250)


@sc(57)
def mojito():
    return bg_moon(290, 200) + tumbler(270, B, 130, 160, 0.3, 4) + mint(270, B - 160, 4, 34) + wedge(255, B - 30, 22, 0, 0.35) + mint(420, B - 4, 3, 26) + wedge(470, B - 4, 24, 180, 0.35) + ground(330, B, 200) + seal(510, 300)


@sc(58)
def margarita():
    return bg_moon(310, 180) + stem_glass(280, B, 'margarita', 0.38, 200) + lime_wheel(360, B - 205, 26, tilt=1) + dots(450, B - 8, 30, 6, 26, r=(1, 2), grey=0.8) + wedge(470, B - 6, 24, 180, 0.35) + ground(330, B, 190) + seal(510, 300)


@sc(59)
def pina_colada():
    o = bg_moon(290, 180)
    o += stroke([(235, B - 250), (220, B - 180), (240, B - 120), (222, B - 50), (250, B - 12)], 4.6) + stroke([(345, B - 250), (360, B - 180), (340, B - 120), (358, B - 50), (330, B - 12)], 4.6)
    o += ellipse(290, B - 250, 56, 10, 2.6) + arc(290, B - 8, 42, 8, 0, 360, 3)
    o += wash(poly([(236, B - 230), (344, B - 230), (350, B - 180), (338, B - 120), (346, B - 50), (330, B - 18), (250, B - 18), (232, B - 50), (242, B - 120), (226, B - 180)]), 0.22, 0.6)
    o += pineapple_wedge(340, B - 252, 34) + stroke([(300, B - 120), (270, B - 300)], 5, t0=0.02, t1=0.05)
    o += coconut_half(450, B - 6, 44)
    return o + ground(340, B, 200) + seal(515, 290)


# La hora del postre
@sc(62)
def wagashi():
    o = bg_swash(250) + plate(220, B - 6, 120, 22)
    for i in range(5):
        a = math.radians(i * 72 - 90)
        o += wash_ellipse(220 + math.cos(a) * 22, B - 46 + math.sin(a) * 12, 24, 16, 0.25, 0.55)
        o += arc(220 + math.cos(a) * 22, B - 46 + math.sin(a) * 12, 26, 18, i * 72 - 170, i * 72 + 10, 3.4)
    o += dots(220, B - 48, 6, 4, 6, r=(1, 1.6), grey=0.9)
    o += stroke([(300, B - 30), (360, B - 66)], 3.4, t1=0.5)  # kuromoji pick
    o += bowl(440, B - 8, 140, 70, 0.5, foam=True)
    return o + ground(320, B, 230) + seal(70, 300)


@sc(63)
def cookies_blanco():
    o = bg_swash(240) + cookie(250, B - 20, 70, 'white') + cookie(250, B - 46, 66, 'white') + cookie(260, B - 72, 62, 'white')
    o += cookie(420, B - 18, 52, 'white') + f'<rect x="460" y="{B-70}" width="34" height="22" rx="3" fill="#fff" stroke="#111" stroke-width="3"/>'
    return o + ground(330, B, 220) + seal(520, 280)


@sc(64)
def cookies_pistacho():
    o = bg_swash(240) + cookie(230, B - 24, 72, 'pist') + cookie(390, B - 20, 64, 'pist')
    o += stroke([(330, B - 70), (300, B - 120), (340, B - 130)], 3, op=0) + cookie(310, B - 96, 60, 'pist')
    for i in range(5):
        o += pistachio(470 + R.uniform(-20, 30), B - 8 - i * 3, 13, R.uniform(-40, 40))
    return o + ground(330, B, 230) + seal(520, 260)


@sc(65)
def bizcocho():
    o = bg_swash(230) + plate(280, B - 4, 170, 26) + round_cake(260, B - 12, 120, 110, 0.35)
    o += cake_slice(450, B - 10, 90, 100, layers=[(1, 0.3)], top=0.35, depth=40)
    o += dots(450, B - 60, 36, 40, 26, r=(0.6, 1.4), grey=0.7)
    return o + ground(320, B, 240) + seal(70, 290)


@sc(66)
def basque():
    o = bg_swash(240)
    o += plate(300, B - 2, 220, 22)
    # crumpled parchment under the slice
    o += stroke([(90, B - 6), (130, B - 26), (170, B - 12), (230, B - 30), (300, B - 14), (380, B - 28), (450, B - 10), (500, B - 24)], 2.4, op=0.55)
    x0, x1, h = 140, 470, 120
    back = [(x0, B - h + 6), (x0 + 30, B - h - 20), (x1 - 20, B - h * 0.45), (x1, B - 12)]
    o += wash(poly([(x0, B - 10), (x0, B - h)] + [(x0 + 30, B - h - 20), (x1 - 20, B - h * 0.45), (x1, B - 12)]), 0.32, 0.6)  # cream interior (side face)
    o += drybrush([(x0 + 4, B - h - 2), (x0 + 40, B - h - 22), (x1 - 40, B - h * 0.5), (x1 - 6, B - 18)], 16, 12, 0.92, 0.85)  # burnt caramel top
    o += stroke([(x0, B - 8), (x0 - 2, B - h * 0.5), (x0 + 4, B - h)], 5, t1=0.1) + stroke([(x0 + 4, B - h), (x0 + 30, B - h - 20), (x1 - 20, B - h * 0.45), (x1, B - 12)], 4.5)
    o += line((x0, B - 8), (x1, B - 10), 4)
    o += stroke([(x0 + 60, B - 70), (x0 + 130, B - 58), (x0 + 190, B - 40)], 2.2, op=0.45)  # creamy texture lines
    o += spoon(500, B - 120, 115, 90)
    return o + ground(300, B, 240) + seal(70, 250)


@sc(67)
def cheesecake_frio():
    o = bg_swash(220) + plate(290, B - 4, 180, 24) + round_cake(290, B - 14, 140, 100, 0.45, crumb=False)
    o += wash(poly([(150, B - 14), (430, B - 14), (430, B - 36), (150, B - 36)]), 0.75, 0.6) + line((152, B - 36), (428, B - 36), 1.6, op=0.7)  # biscuit base
    o += sprig(470, B - 116, -150, 70, 3)
    return o + ground(300, B, 240) + seal(70, 270)


@sc(68)
def tiramisu():
    o = bg_swash(220)
    x0, x1, top = 130, 420, B - 140
    o += wash(poly([(x0 + 4, B - 6), (x1 - 4, B - 6), (x1 - 4, B - 40), (x0 + 4, B - 40)]), 0.55, 0.55)
    o += wash(poly([(x0 + 4, B - 40), (x1 - 4, B - 40), (x1 - 4, B - 75), (x0 + 4, B - 75)]), 0.08, 0.5)
    o += wash(poly([(x0 + 4, B - 75), (x1 - 4, B - 75), (x1 - 4, B - 105), (x0 + 4, B - 105)]), 0.55, 0.55)
    o += wash(poly([(x0 + 4, B - 105), (x1 - 4, B - 105), (x1 - 4, top + 8), (x0 + 4, top + 8)]), 0.08, 0.5)
    o += dots((x0 + x1) / 2, top + 6, 140, 6, 70, r=(0.8, 1.8), grey=0.65)
    o += stroke([(x0, top), (x0, B)], 4.5) + stroke([(x1, top), (x1, B)], 4.5) + line((x0, B), (x1, B), 4.5) + line((x0, top), (x1, top), 2.2, op=0.6)
    o += stroke([(450, B - 8), (560, B - 22)], 18, t0=0.3, t1=0.3, ink='#bbb', op=0.7) + stroke([(450, B - 18), (560, B - 32)], 3.2, t0=0.3, t1=0.3)  # sponge finger
    o += dots(505, B - 22, 44, 5, 12, r=(1, 1.8), grey=0.95)
    return o + ground(330, B, 250) + seal(480, 230)


@sc(69)
def enrollado():
    o = bg_swash(230) + plate(300, B - 4, 190, 24)
    o += stroke([(150, B - 110), (380, B - 110)], 4) + stroke([(150, B - 14), (380, B - 14)], 4)
    o += wash(poly([(150, B - 108), (380, B - 108), (380, B - 16), (150, B - 16)]), 0.35, 0.5)
    o += stroke([(150, B - 110), (128, B - 62), (150, B - 14)], 4)
    o += wash_ellipse(400, B - 62, 46, 48, 0.12, 0.5) + ellipse(400, B - 62, 46, 48, 4.5)
    sp = [(400 + 40 * (1 - t / 4.2 / math.pi) * math.cos(t), B - 62 + 42 * (1 - t / 4.2 / math.pi) * math.sin(t)) for t in np.linspace(0, 4 * math.pi, 40)]
    o += stroke(sp, 4, t0=0.05, t1=0.4, ink='#555')
    o += dots(260, B - 112, 100, 3, 26, r=(0.8, 1.6), grey=0.9)
    return o + ground(300, B, 240) + seal(70, 280)


@sc(70)
def mochi_sc():
    o = bg_swash(240) + plate(290, B - 4, 190, 26) + mochi(200, B - 14, 46) + mochi(300, B - 20, 50) + mochi(400, B - 14, 46, cut=True)
    o += dots(300, B - 4, 150, 10, 30, r=(0.6, 1.4), grey=0.6)
    return o + ground(300, B, 250) + seal(500, 250)


@sc(71)
def helado():
    o = bg_swash(230)
    o += stroke([(210, B - 120), (275, B - 2), (340, B - 120)], 4.5, t0=0.05, t1=0.05)  # cone
    for k in range(5):
        o += line((222 + k * 24, B - 118), (262 + k * 12, B - 30), 1.4, op=0.6)
        o += line((330 - k * 24, B - 118), (290 - k * 12, B - 30), 1.4, op=0.6)
    o += scoop(275, B - 130, 62) + scoop(275, B - 205, 52)
    o += bowl(450, B - 4, 120, 54, 0.15, foot=False) + scoop(450, B - 66, 40)
    return o + ground(330, B, 220) + seal(80, 250)


@sc(72)
def blondies():
    o = bg_swash(250)
    for (x, y, s) in [(200, B - 8, 1.0), (330, B - 8, 1.0), (265, B - 92, 0.95)]:
        w, h, d = 110 * s, 70 * s, 30 * s
        o += wash(poly([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y), (x - w / 2, y)]), 0.35, 0.55)
        o += stroke([(x - w / 2, y), (x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y)], 4, t0=0.05, t1=0.05) + line((x - w / 2, y), (x + w / 2, y), 3.6)
        o += stroke([(x - w / 2 + 8, y - h + 8), (x - 10, y - h + 4), (x + 18, y - h + 10)], 1.6, op=0.6)  # crackle top
        o += dots(x, y - h / 2, w * 0.4, h * 0.3, 8, r=(1, 2), grey=0.08)
    o += dots(430, B - 6, 26, 6, 8, r=(1.4, 2.6), grey=0.9)
    return o + ground(300, B, 230) + seal(470, 250)


@sc(73)
def panna_cotta():
    o = bg_swash(240) + glass(220, B, 110, 140, layers=[(0.7, 0.12), (0.86, 0.5)], taper=12)
    o += plate(410, B - 4, 90, 18) + stroke([(350, B - 10), (370, B - 70), (450, B - 70), (470, B - 10)], 4) + wash(poly([(352, B - 12), (372, B - 68), (448, B - 68), (468, B - 12)]), 0.15, 0.5)
    o += wash_ellipse(410, B - 72, 40, 8, 0.55, 0.7) + spoon(500, B - 120, 60, 90)
    return o + ground(320, B, 220) + seal(70, 260)


@sc(74)
def parfait():
    o = bg_swash(220)
    o += glass(270, B, 120, 240, layers=[(0.2, 0.08), (0.32, 0.6), (0.48, 0.12), (0.6, 0.75), (0.82, 0.4)], taper=26)
    o += dots(270, B - 125, 44, 10, 26, r=(1, 2.4), grey=0.9)
    o += scoop(270, B - 250, 52) + strawberry(310, B - 296, 18)
    o += spoon(420, B - 140, 70, 150)
    return o + ground(320, B, 200) + seal(490, 260)


@sc(75)
def trufas():
    o = bg_swash(250) + plate(300, B - 4, 190, 26)
    for (x, y, r) in [(220, B - 30, 32), (290, B - 30, 34), (360, B - 30, 32), (255, B - 80, 31), (325, B - 80, 31), (290, B - 126, 30)]:
        o += wash_ellipse(x, y, r, r * 0.9, 0.45, 0.55) + ellipse(x, y, r, r * 0.9, 3.8) + dots(x, y, r * 0.7, r * 0.6, 12, r=(0.6, 1.2), grey=0.85)
    o += dots(440, B - 10, 30, 6, 30, r=(0.6, 1.4), grey=0.7)
    return o + ground(300, B, 240) + seal(70, 250)


@sc(76)
def bombones():
    o = bg_swash(240)
    o += stroke([(120, B), (150, B - 90), (470, B - 90), (500, B)], 4, t0=0.05, t1=0.05) + line((120, B), (500, B), 4)
    for i in range(4):
        for j in range(2):
            x = 180 + i * 80 + j * 14; y = B - 26 - j * 40
            o += wash_ellipse(x, y, 28, 18, 0.8, 0.7) + arc(x, y, 30, 20, 180, 360, 3.6) + arc(x, y + 6, 30, 8, 0, 180, 2.4)
    o += arc(190, B - 70, 18, 10, 200, 320, 1.6, ink='#ffffff', op=0.8, filt=None)
    o += wash_ellipse(540, B - 16, 26, 16, 0.85, 0.75) + ellipse(540, B - 16, 26, 16, 3.4) + wash_ellipse(540, B - 18, 14, 9, 0.3, 0.9)  # cut bonbon showing ganache
    return o + ground(310, B, 250) + seal(70, 260)


@sc(77)
def tableta():
    o = bg_swash(230)
    b, P = bar(130, B - 10, 240, 150, 4, 3, 0.55)
    o += b
    for _ in range(9):
        u, v = R.uniform(0.08, 0.92), R.uniform(0.12, 0.88)
        x, y = P(u, v)
        o += pistachio(x, y, 9, R.uniform(-40, 40)) if R.random() < 0.6 else petal(x, y, 8, R.uniform(0, 360))
    o += petal(450, B - 20, 13, -30) + petal(490, B - 6, 11, 40) + pistachio(520, B - 30, 12, 20)
    return o + ground(320, B, 230) + seal(500, 250)


# Brunch, mesa salada
@sc(80)
def cruasanes():
    o = bg_bamboo(470) + plate(260, B - 4, 190, 28) + croissant(260, B - 56, 1.35)
    o += dots(260, B - 76, 90, 14, 22, r=(0.6, 1.2), grey=0.7)
    return o + ground(300, B, 240) + seal(70, 250)


@sc(81)
def napolitanas_crema():
    o = bg_bamboo(480) + plate(250, B - 4, 190, 26)
    for (x, y) in [(180, B - 36), (320, B - 30), (250, B - 84)]:
        o += wash(poly([(x - 62, y - 26), (x + 62, y - 26), (x + 62, y + 12), (x - 62, y + 12)]), 0.3, 0.5)
        o += stroke([(x - 62, y - 26), (x + 62, y - 26)], 3.6) + stroke([(x - 62, y + 12), (x + 62, y + 12)], 3.6)
        o += ellipse(x - 62, y - 7, 9, 19, 3) + ellipse(x + 62, y - 7, 9, 19, 3)
        o += stroke([(x - 40, y - 8), (x, y - 12), (x + 40, y - 8)], 6, ink='#777', op=0.7)  # crema line
    return o + ground(300, B, 240) + seal(70, 260)


@sc(82)
def tortitas():
    o = bg_bamboo(480) + plate(260, B - 4, 170, 26) + pancakes(260, B - 14, 5, 110)
    o += blueberry(150, B - 20, 9) + blueberry(170, B - 12, 9) + strawberry(380, B - 30, 22)
    return o + ground(300, B, 240) + seal(70, 230)


@sc(83)
def avena():
    o = bg_bamboo(490) + jar(230, B, 120, 170, layers=[(0.45, 0.12), (0.7, 0.45), (0.85, 0.08)])
    o += dots(230, B - 120, 45, 18, 30, r=(1, 2), grey=0.85)  # chia
    o += blueberry(205, B - 172, 9) + strawberry(250, B - 180, 18) + blueberry(232, B - 168, 8)
    o += spoon(390, B - 26, -10, 120) + dots(470, B - 8, 26, 5, 12, r=(1.6, 3), grey=0.3, op=0.7)  # oats
    return o + ground(300, B, 220) + seal(70, 250)


@sc(84)
def tempura():
    o = bg_bamboo(500)
    o += stroke([(80, B - 4), (110, B - 100), (400, B - 112), (430, B - 6)], 2.4, op=0.5)  # paper
    def blob(cx, cy, rx, ry):
        pts = [(cx + rx * (1 + R.uniform(-0.12, 0.12)) * math.cos(a), cy + ry * (1 + R.uniform(-0.15, 0.15)) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 22)]
        return wash(poly(pts), 0.22, 0.55) + stroke(pts, 3.2, t0=0.02, t1=0.02) + dots(cx, cy, rx * 0.7, ry * 0.6, 10, r=(0.8, 1.6), grey=0.6)
    o += blob(180, B - 40, 70, 26)
    o += blob(300, B - 64, 64, 30)
    o += stroke([(350, B - 80), (378, B - 104), (392, B - 92)], 5) + stroke([(350, B - 80), (382, B - 74)], 4)  # shrimp tail
    o += blob(220, B - 92, 46, 22) + stroke([(250, B - 108), (300, B - 140), (310, B - 150)], 3.6)  # asparagus tip
    o += leaf(306, B - 150, -60, 18, fill=0.6)
    o += bowl(470, B - 6, 80, 34, 0.25, foot=False) + dots(470, B - 42, 28, 5, 22, r=(0.8, 1.8), grey=0.65)
    return o + ground(300, B, 230) + seal(520, 250)


@sc(85)
def soba():
    o = bg_bamboo(510)
    o += stroke([(90, B - 10), (370, B - 10)], 4) + stroke([(110, B - 60), (350, B - 60)], 3) + stroke([(90, B - 10), (110, B - 60)], 3) + stroke([(370, B - 10), (350, B - 60)], 3)
    for k in range(12):
        o += line((100 + k * 22, B - 14), (114 + k * 20, B - 56), 1.2, op=0.5)
    for k in range(7):
        pts = [(140 + t * 180, B - 66 - k * 6 + math.sin(t * 12 + k) * 7) for t in np.linspace(0, 1, 8)]
        o += stroke(pts, 2.4, t0=0.1, t1=0.1, op=0.85)
    o += dots(230, B - 104, 50, 6, 16, r=(1, 2), grey=0.7) + dots(250, B - 108, 30, 4, 12, r=(1.4, 2.4), grey=0.25)
    o += glass(440, B, 70, 60, layers=[(0.7, 0.75)], taper=4) + chopsticks(380, B - 120, -14, 170)
    return o + ground(300, B, 240) + seal(70, 250)


@sc(86)
def salmon():
    o = bg_bamboo(500) + plate(270, B - 4, 200, 28)
    pts = [(130, B - 30), (200, B - 74), (330, B - 80), (400, B - 50), (380, B - 20), (180, B - 14)]
    o += wash(poly(pts), 0.4, 0.55) + stroke(pts + [pts[0]], 4.4, t0=0.04, t1=0.04)
    o += dots(270, B - 62, 110, 12, 60, r=(0.8, 1.8), grey=0.9) + dots(270, B - 64, 100, 10, 26, r=(1, 1.8), grey=0.05, op=1)
    for k in range(5):
        o += arc(190 + k * 40, B - 40, 20, 14, 120, 240, 1.4, op=0.5)
    o += wedge(430, B - 24, 24, 200, 0.3)
    return o + ground(300, B, 240) + seal(70, 240)


@sc(87)
def mayonesa():
    o = bg_bamboo(500) + bowl(240, B - 4, 170, 76, 0.2, foot=True)
    o += stroke([(200, B - 84), (240, B - 96), (280, B - 86)], 7, ink='#ffffff', op=1, filt=None) + stroke([(190, B - 84), (240, B - 100), (290, B - 84)], 2.6, op=0.7)
    o += stroke([(300, B - 70), (380, B - 160)], 4.5, t0=0.02, t1=0.05)  # whisk handle
    o += ellipse(400, B - 36, 30, 38, 4) + wash_ellipse(400, B - 36, 28, 36, 0.08, 0.5)  # egg
    o += arc(460, B - 22, 28, 18, 180, 360, 4) + wash_ellipse(460, B - 16, 12, 8, 0.5, 0.8)  # half shell
    return o + ground(320, B, 220) + seal(70, 260)


@sc(88)
def napolitanas_queso():
    o = bg_bamboo(500) + plate(230, B - 4, 170, 26)
    for (x, y) in [(170, B - 34), (290, B - 34), (230, B - 78)]:
        o += wash(poly([(x - 54, y - 20), (x + 54, y - 20), (x + 54, y + 12), (x - 54, y + 12)]), 0.32, 0.5)
        o += stroke([(x - 54, y - 20), (x - 30, y - 28), (x + 30, y - 18), (x + 54, y - 22)], 3.6) + stroke([(x - 54, y + 12), (x + 54, y + 12)], 3.4)
        o += stroke([(x - 54, y - 20), (x - 58, y - 4), (x - 54, y + 12)], 3) + stroke([(x + 54, y - 22), (x + 58, y - 4), (x + 54, y + 12)], 3)
        o += dots(x, y - 10, 40, 6, 10, r=(1, 1.8), grey=0.6)
    o += wash(poly([(380, B - 4), (500, B - 4), (470, B - 70)]), 0.15, 0.5) + stroke([(380, B - 4), (470, B - 70), (500, B - 4)], 4) + line((380, B - 4), (500, B - 4), 3.4)  # parmesan wedge
    o += dots(458, B - 30, 20, 16, 10, r=(1, 2.2), grey=0.6)
    return o + ground(300, B, 240) + seal(520, 240)


# Navidad
@sc(90)
def bandeja():
    o = bg_pine() + tray(300, B, 440, 60)
    o += star_shape(160, B - 60, 30, fill=0.4) + star_shape(210, B - 40, 24, fill=0.4)
    o += mandarin(300, B - 52, 34)
    b, P = bar(360, B - 30, 110, 60, 3, 2, 0.6); o += b
    o += pistachio(470, B - 44, 11, 20) + pistachio(490, B - 30, 10, -30)
    return o + seal(510, 280)


@sc(91)
def turron():
    o = bg_pine()
    x0, x1, y0, h, d = 120, 380, B - 6, 70, 40
    o += wash(poly([(x0, y0), (x1, y0), (x1, y0 - h), (x0, y0 - h)]), 0.2, 0.55) + wash(poly([(x0, y0 - h), (x1, y0 - h), (x1 + d, y0 - h - d * 0.6), (x0 + d, y0 - h - d * 0.6)]), 0.3, 0.55)
    o += stroke([(x0, y0), (x1, y0), (x1, y0 - h), (x0, y0 - h), (x0, y0)], 4, t0=0.03, t1=0.03)
    o += stroke([(x0, y0 - h), (x0 + d, y0 - h - d * 0.6), (x1 + d, y0 - h - d * 0.6), (x1, y0 - h)], 3.6) + stroke([(x1 + d, y0 - h - d * 0.6), (x1 + d, y0 - d * 0.6), (x1, y0)], 3.6)
    o += dots((x0 + x1) / 2, y0 - h / 2, 120, 28, 50, r=(1.4, 3), grey=0.12, op=0.9)
    for _ in range(8):
        o += pistachio(R.uniform(x0 + 20, x1 - 20), R.uniform(y0 - h + 12, y0 - 12), 8, R.uniform(-40, 40))
    # cut piece
    o += wash(poly([(420, y0), (490, y0), (490, y0 - h), (420, y0 - h)]), 0.2, 0.55) + stroke([(420, y0), (490, y0), (490, y0 - h), (420, y0 - h), (420, y0)], 4, t0=0.03, t1=0.03)
    o += dots(455, y0 - h / 2, 28, 26, 14, r=(1.4, 2.6), grey=0.12) + pistachio(455, y0 - 40, 8, 10)
    return o + ground(310, B, 230) + seal(510, 290)


@sc(92)
def estrellas():
    o = bg_pine()
    for (x, y, r) in [(170, B - 30, 46), (290, B - 22, 40), (230, B - 78, 38), (380, B - 36, 34)]:
        o += star_shape(x, y, r, rot=R.uniform(-100, -80), fill=0.35) + dots(x, y, r * 0.3, r * 0.15, 6, r=(1, 1.8), grey=0.08)
    o += wash_ellipse(480, B - 30, 46, 30, 0.35, 0.55) + ellipse(480, B - 30, 46, 30, 4) + ellipse(480, B - 30, 36, 22, 1.4, op=0.6)  # orange half
    for i in range(10):
        a = i * math.pi / 5
        o += line((480, B - 30), (480 + math.cos(a) * 32, B - 30 + math.sin(a) * 19), 1.2, op=0.6)
    o += orange_peel(400, B - 100, 90)
    return o + ground(320, B, 230) + seal(70, 300)


@sc(93)
def mandarinas():
    o = bg_pine() + plate(270, B - 4, 190, 26)
    for i in range(6):
        x = 150 + i * 46; y = B - 22 - (i % 2) * 8
        a = -20 + i * 8
        o += leaf(x, y + 4, -90 + a, 62, w=34, veins=False, fill=0.2)
        o += wash(poly([(x - 14, y - 40 + a * 0.2), (x + 14, y - 40 + a * 0.2), (x + 4, y - 60 + a * 0.2), (x - 6, y - 60)]), 0.85, 0.75)  # dipped tip
        o += dots(x, y - 48, 8, 6, 5, r=(1, 1.6), grey=0.15)
    o += mandarin(470, B - 40, 38)
    return o + ground(300, B, 240) + seal(70, 290)


@sc(94)
def nochebuena():
    o = bg_pine() + shadow(260, B, 90) + mug(260, B - 4, 135, 118, 0.18, art='heart')
    o += orange_peel(360, B - 20, 120) + snow_pine(380, B - 60, 100)
    return o + ground(310, B, 220) + seal(515, 270)


# Hana · belleza
@sc(96)
def seguridad():
    o = bg_camellia()
    o += stroke([(100, B - 10), (200, B - 30), (330, B - 22), (380, B - 6)], 26, t0=0.15, t1=0.2, ink='#cfcfcf', op=0.8) + stroke([(100, B - 22), (200, B - 44), (330, B - 36)], 3.6) + stroke([(110, B - 4), (380, B - 4)], 3.2)  # folded towel
    o += bowl(250, B - 50, 110, 48, 0.12, foot=False)
    o += leaf(330, B - 70, -40, 60, fill=0.45)
    return o + ground(300, B, 220) + seal(70, 260)


@sc(97)
def aloe():
    o = bg_camellia()
    o += stroke([(120, B - 4), (150, B - 120), (220, B - 230)], 22, t0=0.05, t1=0.7, ink='#888', op=0.6) + stroke([(110, B - 4), (140, B - 120), (215, B - 232)], 3.6, t1=0.6) + stroke([(132, B - 4), (164, B - 118), (222, B - 228)], 3, t1=0.6)
    o += dots(150, B - 110, 8, 60, 8, r=(1, 1.6), grey=0.7)
    o += bowl(320, B - 4, 140, 62, 0.4, foot=True)
    o += stroke([(380, B - 70), (450, B - 160)], 4, t0=0.02, t1=0.05) + stroke([(372, B - 60), (386, B - 80)], 14, t0=0.3, t1=0.05)  # mask brush
    return o + ground(300, B, 220) + seal(520, 230)


@sc(98)
def miel():
    o = bg_camellia()
    o += jar(190, B, 110, 130, layers=[(0.85, 0.55)], lid=False)
    o += stroke([(240, B - 200), (330, B - 150)], 4, t0=0.02, t1=0.05)  # dipper
    for k in range(4):
        o += ellipse(230 - k * 2, B - 210 + k * 9, 16, 5, 2.6)
    o += stroke([(214, B - 180), (214, B - 140)], 4, t0=0.05, t1=0.6, ink='#666')  # drip
    o += bowl(380, B - 4, 130, 56, 0.5, foot=False)
    return o + ground(300, B, 220) + seal(520, 230)


@sc(99)
def arcilla():
    o = bg_camellia() + bowl(250, B - 4, 170, 70, 0.2, foot=True)
    o += stroke([(190, B - 76), (230, B - 104), (270, B - 108), (310, B - 80)], 4) + dots(250, B - 92, 50, 12, 40, r=(0.6, 1.4), grey=0.7)  # powder heap
    o += stroke([(330, B - 20), (450, B - 60)], 6, t0=0.05, t1=0.2) + ellipse(460, B - 63, 16, 7, 3, rot=-20)  # spatula
    o += stroke([(420, B - 140), (412, B - 118), (420, B - 108), (428, B - 118), (420, B - 140)], 2.6, t0=0.05, t1=0.05)  # water drop
    return o + ground(300, B, 220) + seal(70, 240)


@sc(100)
def exfoliante():
    o = bg_camellia()
    o += glass(230, B, 140, 110, layers=[(0.85, 0.3)], taper=0) + dots(230, B - 70, 58, 30, 60, r=(0.8, 1.6), grey=0.9)
    o += ellipse(230 + 155, B - 6, 62, 10, 3) + arc(230 + 155, B - 16, 62, 10, 180, 360, 3)  # lid
    o += coconut_half(420, B - 70, 40)
    o += dots(320, B - 6, 30, 5, 18, r=(0.8, 1.6), grey=0.85)
    return o + ground(300, B, 230) + seal(70, 240)


@sc(101)
def labios():
    o = bg_camellia()
    o += ellipse(220, B - 40, 60, 16, 3.6) + arc(220, B - 14, 60, 16, 0, 180, 3.6) + line((160, B - 40), (162, B - 14), 3.4) + line((280, B - 40), (278, B - 14), 3.4)
    o += wash_ellipse(220, B - 40, 54, 12, 0.35, 0.6) + dots(220, B - 40, 46, 9, 30, r=(0.7, 1.3), grey=0.9)
    o += stroke([(300, B - 100), (400, B - 40)], 4, t0=0.02, t1=0.05)
    for k in range(4):
        o += ellipse(300 - k * 2, B - 108 + k * 8, 14, 4.6, 2.4)
    o += stroke([(288, B - 86), (288, B - 60)], 3.6, t0=0.05, t1=0.6, ink='#666')
    o += leaf(430, B - 20, -150, 60, fill=0.45)
    return o + ground(300, B, 220) + seal(500, 260)


@sc(102)
def retirar():
    o = bg_camellia()
    o += stroke([(130, 120), (330, 120)], 5) + ellipse(140, 120, 6, 6, 2.6) + ellipse(320, 120, 6, 6, 2.6)  # rail
    o += stroke([(160, 124), (150, 220), (165, 300)], 4) + stroke([(290, 124), (300, 220), (285, 300)], 4) + stroke([(165, 300), (225, 290), (285, 300)], 4)
    o += wash(poly([(160, 124), (290, 124), (300, 220), (285, 300), (165, 300), (150, 220)]), 0.12, 0.6)
    o += line((168, 270), (282, 270), 1.6, op=0.6)
    o += bowl(400, B - 4, 120, 52, 0.08, foot=True)
    return o + ground(290, B, 220) + seal(500, 260)
