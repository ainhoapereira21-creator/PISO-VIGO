"""Chapter-opener vignettes (drawn black-on-white, inverted to paper-white ink later)."""
import math
from ink import *
from obj import *
from scenes import cake_slice, round_cake, croissant, star_shape

B = 410
OP = {}


def op(p):
    def deco(f):
        OP[p] = f
        return f
    return deco


@op(11)  # I · De la hoja al cuenco — Uji hills, tea rows, a flowering sprig
def hoja():
    o = moon(420, 150, 46, 0.3)
    for k, (y, a) in enumerate([(300, 0.35), (340, 0.5), (380, 0.7)]):
        o += drybrush([(60, y + 20), (200, y - 18 - k * 4), (340, y + 6), (540, y - 14)], 18, 12, a, 0.55)
    for k in range(6):
        o += stroke([(80 + k * 10, 400 - k * 4), (300, 360 - k * 6), (540, 392 - k * 3)], 1.6, op=0.45)
    o += sprig(170, 400, -72, 230, 6, flower=True)
    return o


@op(17)  # II · El primer cuenco — bowl seen from above, foam swirl, whisk resting
def primer_cuenco():
    o = enso(300, 250, 170, 0.6, 26)
    o += wash_ellipse(300, 260, 120, 120, 0.15, 0.5) + ellipse(300, 260, 122, 122, 6) + ellipse(300, 260, 96, 96, 2.4, op=0.7)
    o += wash_ellipse(300, 260, 92, 92, 0.45, 0.7)
    sp = [(300 + 70 * (1 - t / 13) * math.cos(t), 260 + 70 * (1 - t / 13) * math.sin(t)) for t in np.linspace(0, 12, 50)]
    o += stroke(sp, 2.6, t0=0.05, t1=0.5, ink='#ffffff', op=0.9, filt=None)
    o += dots(300, 260, 80, 80, 40, r=(0.8, 1.8), grey=0.02, op=0.9)
    o += chashaku(120, 420, 170, -6)
    return o


@op(25)  # III · Fuera de casa — takeaway cup on a bistro table, café awning
def fuera():
    o = ''
    for k in range(7):
        x = 110 + k * 55
        o += stroke([(x, 70), (x + 27, 108), (x + 55, 70)], 3.6, t0=0.05, t1=0.05)
        o += wash(poly([(x, 70), (x + 27, 108), (x + 55, 70)]), 0.6 if k % 2 else 0.15, 0.55)
    o += line((100, 70), (500, 70), 5)
    o += ellipse(300, 330, 140, 22, 5) + stroke([(300, 352), (300, 450)], 6) + stroke([(250, 452), (300, 444), (350, 452)], 5)
    o += glass(300, 318, 74, 130, layers=[], taper=12)
    o += f'<rect x="262" y="226" width="76" height="40" fill="#555" fill-opacity=".55"/>'
    o += stroke([(258, 186), (342, 186)], 9, t0=0.05, t1=0.05) + ellipse(300, 180, 40, 7, 3)
    o += stroke([(140, 300), (90, 330), (80, 450)], 4) + stroke([(140, 300), (150, 450)], 4)  # chair
    return o


@op(31)  # IV · Una pausa a tu medida — steaming cup by a window, a moment to stop
def pausa():
    o = stroke([(140, 80), (140, 330)], 5) + stroke([(460, 80), (460, 330)], 5) + arc(300, 80, 160, 70, 180, 360, 5)
    o += line((300, 14), (300, 330), 2.6, op=0.7) + line((140, 190), (460, 190), 2.6, op=0.7)
    o += moon(380, 120, 28, 0.35)
    o += line((100, 336), (500, 336), 6)
    o += bowl(300, 320, 130, 62, 0.4, foot=True)
    for k in range(3):
        x = 270 + k * 30
        o += stroke([(x, 240), (x - 12, 210), (x + 8, 180), (x - 4, 150)], 2.6, t0=0.2, t1=0.6, op=0.75)
    return o


@op(33)  # V · Cafés y lattes — milk jug pouring a rosetta into a cup
def lattes():
    o = enso(300, 260, 160, 0.55, 24)
    o += mug(270, 380, 150, 120, 0.5, art='rosetta')
    o += stroke([(330, 140), (420, 110), (440, 160), (400, 220), (346, 200)], 5)  # jug body
    o += wash(poly([(332, 142), (418, 114), (436, 160), (400, 216), (348, 198)]), 0.1, 0.5)
    o += stroke([(336, 150), (300, 178)], 4.5, t1=0.2) + stroke([(300, 180), (290, 250)], 4, t0=0.1, t1=0.6, ink='#888')
    o += stroke([(430, 130), (470, 130), (470, 175), (440, 180)], 4.5)
    return o


@op(47)  # VI · Otras bebidas — three glasses of different heights with citrus and bubbles
def otras():
    o = moon(300, 200, 120, 0.22)
    o += glass(200, B, 70, 150, layers=[(0.8, 0.3)], ice=2) + lime_wheel(200, B - 150, 20)
    o += glass(300, B, 80, 230, layers=[(0.85, 0.18)], ice=3, straw=True) + bubbles(300, B - 110, 26, 80, 14)
    o += glass(400, B, 76, 120, layers=[(0.75, 0.5)], ice=1) + mint(400, B - 120, 3, 22)
    return o + ground(300, B + 2, 180)


@op(53)  # VII · Cócteles — two coupes toasting, shaker behind, evening moon
def cocteles():
    o = moon(300, 130, 70, 0.3)
    o += '<g transform="rotate(-9 220 410)">' + stem_glass(220, B, 'coupe', 0.4, 200) + '</g>'
    o += '<g transform="rotate(9 380 410)">' + stem_glass(380, B, 'coupe', 0.4, 200) + '</g>'
    o += dots(300, 205, 12, 12, 6, r=(1.5, 3), grey=0.9)  # clink sparkle
    for a in range(0, 360, 45):
        o += line((300 + 14 * math.cos(math.radians(a)), 200 + 14 * math.sin(math.radians(a))), (300 + 26 * math.cos(math.radians(a)), 200 + 26 * math.sin(math.radians(a))), 1.8, op=0.8)
    return o + ground(300, B + 2, 190)


@op(61)  # VIII · La hora del postre — cake stand with dome
def postre():
    o = swash(80, 250, 440, 0.5, 70)
    o += round_cake(300, 330, 110, 80, 0.35)
    o += stroke([(160, 340), (440, 340)], 6) + stroke([(300, 342), (300, 400)], 6) + stroke([(240, 404), (300, 396), (360, 404)], 5)
    o += stroke([(170, 334), (176, 210), (230, 150), (300, 138), (370, 150), (424, 210), (430, 334)], 4, t0=0.05, t1=0.05, op=0.8)  # glass dome
    o += ellipse(300, 132, 12, 7, 3) + arc(260, 200, 60, 50, 200, 250, 2.6, ink='#ffffff', op=0.9, filt=None)
    return o


@op(79)  # IX · Brunch, mesa salada y Navidad — set table: plate, chopsticks, cup and a pine sprig
def brunch():
    o = bamboo_leaves(500, 400, 1.1)
    o += ellipse(260, 360, 150, 34, 5) + ellipse(260, 360, 110, 24, 2, op=0.6)
    o += croissant(260, 330, 0.9)
    o += chopsticks(80, 420, -4, 200)
    o += mug(450, 380, 80, 70, 0.5, art=None, handle=True)
    o += snow_pine(70, 250, 110) + star_shape(200, 200, 22, fill=0.3)
    return o


@op(95)  # X · Hana — a large camellia in bloom with leaves
def hana():
    o = enso(300, 240, 170, 0.5, 22)
    for i in range(6):
        a = math.radians(i * 60 + 10)
        cx, cy = 300 + math.cos(a) * 44, 230 + math.sin(a) * 40
        o += wash_ellipse(cx, cy, 52, 40, 0.12, 0.5)
        o += arc(cx, cy, 54, 42, math.degrees(a) - 120, math.degrees(a) + 120, 3.6)
    o += wash_ellipse(300, 230, 26, 24, 0.55, 0.7) + dots(300, 230, 22, 20, 30, r=(1, 2.2), grey=0.95)
    o += leaf(230, 300, 150, 120, fill=0.5) + leaf(370, 300, 30, 110, fill=0.5) + leaf(300, 320, 95, 90, fill=0.3)
    o += stroke([(300, 330), (310, 400), (300, 450)], 4)
    return o
