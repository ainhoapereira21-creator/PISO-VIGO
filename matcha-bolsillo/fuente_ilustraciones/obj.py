"""Objects drawn with the brush toolkit. All take a base point and size."""
import math
from ink import *


# ---------- vessels ----------
def mug(cx, base, w=120, h=110, liquid=0.45, art=None, handle=True):
    rx, ry = w / 2, w * 0.13
    top = base - h
    o = wash(poly([(cx - rx + 4, top + 6), (cx + rx - 4, top + 6), (cx + rx - 8, base - 6), (cx - rx + 8, base - 6)]), 0.12, 0.5)
    o += wash_ellipse(cx, top, rx - 5, ry - 3, liquid, 0.7)
    o += stroke([(cx - rx, top), (cx - rx + 2, top + h * 0.5), (cx - rx + 9, base - 4), (cx - rx + 22, base)], 5.5, t1=0.2)
    o += stroke([(cx + rx, top), (cx + rx - 2, top + h * 0.5), (cx + rx - 9, base - 4), (cx + rx - 22, base)], 5, t1=0.2)
    o += line((cx - rx + 20, base), (cx + rx - 20, base), 3.5)
    o += ellipse(cx, top, rx, ry, 3.6)
    if handle:
        o += stroke([(cx + rx - 1, top + h * 0.2), (cx + rx + 30, top + h * 0.22), (cx + rx + 34, top + h * 0.55), (cx + rx - 5, top + h * 0.72)], 6, t0=0.1, t1=0.25)
    if art == 'heart':
        o += stroke([(cx, top + ry * 0.7), (cx - 16, top - 2), (cx - 7, top - ry * 0.55), (cx, top - 1)], 3, t0=0.2, t1=0.2, ink='#fbfaf7', op=1, filt=None)
        o += stroke([(cx, top + ry * 0.7), (cx + 16, top - 2), (cx + 7, top - ry * 0.55), (cx, top - 1)], 3, t0=0.2, t1=0.2, ink='#fbfaf7', op=1, filt=None)
    elif art == 'rosetta':
        for i in range(5):
            y = top - ry * 0.5 + i * ry * 0.25
            o += arc(cx, y, 15 - i * 2, 3, 200, 340, 2.2, ink='#fbfaf7', op=1, filt=None)
        o += line((cx, top - ry * 0.6), (cx, top + ry * 0.7), 1.6, ink='#fbfaf7', op=1, filt=None)
    return o


def glass(cx, base, w=90, h=200, layers=(), ice=0, straw=False, taper=8, rim=True):
    """Tall glass. layers: list of (fraction_from_bottom_top, grey) bottom→top."""
    rx, ry = w / 2, w * 0.12
    top = base - h
    o = ''
    lo = 0.0
    for frac, g in layers:
        y0 = base - h * lo - 3; y1 = base - h * frac
        k0 = rx - 3 - taper * (1 - lo); k1 = rx - 3 - taper * (1 - frac)
        o += wash(poly([(cx - k1, y1), (cx + k1, y1), (cx + k0, y0), (cx - k0, y0)]), g, 0.62)
        lo = frac
    for i in range(ice):
        x = cx + R.uniform(-rx * 0.45, rx * 0.45); y = top + 20 + i * (h * 0.5 / max(ice, 1)) + R.uniform(-6, 6)
        s = R.uniform(15, 21); a = math.radians(R.uniform(-25, 25))
        pts = [(x + s * math.cos(a + k * math.pi / 2) / 1.4, y + s * math.sin(a + k * math.pi / 2) / 1.4) for k in range(5)]
        o += stroke(pts, 1.6, t0=0.05, t1=0.1, op=0.75)
    if straw:
        o += stroke([(cx + rx * 0.25, base - h * 0.35), (cx + rx * 0.55, top - 45)], 5, t0=0.02, t1=0.05)
    o += stroke([(cx - rx, top), (cx - rx + taper * 0.5, top + h * 0.5), (cx - rx + taper, base)], 3.8, t1=0.12)
    o += stroke([(cx + rx, top), (cx + rx - taper * 0.5, top + h * 0.5), (cx + rx - taper, base)], 3.4, t1=0.12)
    o += arc(cx, base, rx - taper, ry * 0.8, 10, 170, 3.2)
    if rim:
        o += ellipse(cx, top, rx, ry, 2.6)
    return o


def bowl(cx, base, w=170, h=80, fill=0.5, foot=True, foam=False):
    rx = w / 2; ry = w * 0.11; top = base - h
    o = wash(poly([(cx - rx + 8, top + 8)] + [(cx + rx * math.cos(a) * 0.92, top + 4 + h * 0.92 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)] + [(cx + rx - 8, top + 8)]), 0.1, 0.45)
    o += wash_ellipse(cx, top, rx - 6, ry - 2, fill, 0.75)
    if foam:
        o += dots(cx, top, rx * 0.7, ry * 0.5, 26, r=(0.8, 2), grey=0.02, op=0.9)
    o += stroke([(cx - rx, top)] + [(cx + rx * math.cos(a), top + h * math.sin(a)) for a in np.linspace(math.pi, 0, 9)][1:-1] + [(cx + rx, top)], 6, t0=0.08, t1=0.2,
                press=[0.6, 1, 1.15, 1, 0.7])
    o += ellipse(cx, top, rx, ry, 3)
    if foot:
        o += stroke([(cx - 24, base + 1), (cx - 22, base + 11), (cx + 22, base + 11), (cx + 24, base + 1)], 3.5, t0=0.1, t1=0.1)
    return o


def plate(cx, y, rx=110, ry=20):
    return ellipse(cx, y, rx, ry, 3.4) + arc(cx, y + 3, rx * 0.72, ry * 0.62, 20, 160, 1.6, op=0.6)


def stem_glass(cx, base, kind='coupe', fill=0.45, h=210):
    o = ''
    foot = arc(cx, base, 42, 7, 0, 360, 3)
    if kind == 'coupe':
        top = base - h; ry = 10
        o += wash(poly([(cx - 72, top + 2)] + [(cx + 72 * math.cos(a), top + 48 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)]), fill, 0.6)
        o += stroke([(cx - 76, top)] + [(cx + 76 * math.cos(a), top + 52 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)][1:-1] + [(cx + 76, top)], 4.2)
        o += ellipse(cx, top, 76, ry, 2.5)
        o += line((cx, top + 52), (cx, base - 4), 3.2)
    elif kind == 'martini':
        top = base - h
        o += wash(poly([(cx - 70, top + 8), (cx + 70, top + 8), (cx, top + 80)]), fill, 0.6)
        o += stroke([(cx - 82, top), (cx, top + 88)], 4.2, t1=0.1) + stroke([(cx + 82, top), (cx, top + 88)], 4, t1=0.1)
        o += ellipse(cx, top, 82, 10, 2.4)
        o += line((cx, top + 88), (cx, base - 4), 3.2)
    elif kind == 'wine':
        top = base - h
        o += wash(poly([(cx - 52, top + 50)] + [(cx + 55 * math.cos(a), top + 60 + 70 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)] + [(cx + 52, top + 50)]), fill, 0.55)
        o += stroke([(cx - 46, top), (cx - 58, top + 60), (cx - 40, top + 118), (cx, top + 132)], 4.2)
        o += stroke([(cx + 46, top), (cx + 58, top + 60), (cx + 40, top + 118), (cx, top + 132)], 4)
        o += ellipse(cx, top, 46, 8, 2.4)
        o += line((cx, top + 132), (cx, base - 4), 3)
    elif kind == 'margarita':
        top = base - h
        o += wash(poly([(cx - 78, top + 6), (cx + 78, top + 6), (cx + 50, top + 40), (cx + 26, top + 48), (cx + 22, top + 78), (cx - 22, top + 78), (cx - 26, top + 48), (cx - 50, top + 40)]), fill, 0.55)
        o += stroke([(cx - 84, top), (cx - 52, top + 42), (cx - 26, top + 50), (cx - 22, top + 84), (cx, top + 92)], 4)
        o += stroke([(cx + 84, top), (cx + 52, top + 42), (cx + 26, top + 50), (cx + 22, top + 84), (cx, top + 92)], 4)
        o += ellipse(cx, top, 84, 10, 2.4)
        o += dots(cx, top - 2, 84, 7, 40, r=(0.8, 1.8), grey=0.85)
        o += line((cx, top + 92), (cx, base - 4), 3)
    return o + foot


def tumbler(cx, base, w=120, h=120, fill=0.35, ice=3):
    return glass(cx, base, w, h, layers=[(0.78, fill)], ice=ice, taper=6)


def jar(cx, base, w=110, h=140, layers=(), lid=True):
    o = glass(cx, base, w, h, layers=layers, taper=0, rim=True)
    o += stroke([(cx - w / 2 + 2, base - h + 14), (cx + w / 2 - 2, base - h + 14)], 2, op=0.6)
    if lid:
        lx = cx + w * 0.95
        o += ellipse(lx, base - 8, w * 0.42, 9, 3) + arc(lx, base - 18, w * 0.42, 9, 180, 360, 3)
        o += line((lx - w * 0.42, base - 18), (lx - w * 0.42, base - 8), 2.5) + line((lx + w * 0.42, base - 18), (lx + w * 0.42, base - 8), 2.5)
    return o


def spoon(x, y, ang=-30, L=120):
    a = math.radians(ang)
    ex, ey = x + math.cos(a) * L, y + math.sin(a) * L
    return stroke([(x, y), (ex, ey)], 4, t0=0.05, t1=0.05) + ellipse(x - math.cos(a) * 12, y - math.sin(a) * 12, 15, 9, 3, rot=ang)


def chasen(cx, base, h=110):
    o = ''
    top = base - h
    for i in range(13):
        t = i / 12
        xb = cx - 30 + 60 * t
        o += stroke([(cx - 9 + 18 * t, top + 46), (xb + (t - 0.5) * 10, base - 20), (xb, base)], 1.6, t0=0.05, t1=0.5, op=0.85)
    o += stroke([(cx - 9, top), (cx - 10, top + 48)], 5) + stroke([(cx + 9, top), (cx + 10, top + 48)], 5)
    o += ellipse(cx, top, 9, 3, 2.4) + line((cx - 11, top + 30), (cx + 11, top + 30), 2.4)
    return o


def chashaku(x, y, L=150, ang=-8):
    a = math.radians(ang)
    return stroke([(x, y), (x + math.cos(a) * L * 0.5, y + math.sin(a) * L * 0.5 - 2), (x + math.cos(a) * L, y + math.sin(a) * L - 6)], 4.5, t0=0.04, t1=0.3) + \
        line((x + math.cos(a) * L * 0.45, y - 4), (x + math.cos(a) * L * 0.45, y + 4), 2.2)


def chopsticks(x, y, ang=-12, L=210):
    a = math.radians(ang)
    o = ''
    for d in (0, 9):
        o += stroke([(x, y + d), (x + math.cos(a) * L, y + d + math.sin(a) * L - d * 0.3)], 4.5, t0=0.02, t1=0.6)
    return o


# ---------- produce & garnish ----------
def strawberry(x, y, s=22, ang=0):
    o = stroke([(x - s * 0.55, y - s * 0.4), (x - s * 0.5, y + s * 0.2), (x, y + s * 0.75)], 3, t1=0.2) + \
        stroke([(x + s * 0.55, y - s * 0.4), (x + s * 0.5, y + s * 0.2), (x, y + s * 0.75)], 3, t1=0.2)
    o += wash(poly([(x - s * 0.5, y - s * 0.35), (x + s * 0.5, y - s * 0.35), (x, y + s * 0.7)]), 0.55, 0.6)
    o += dots(x, y + s * 0.05, s * 0.32, s * 0.3, 7, r=(0.8, 1.2), grey=0.05, op=1)
    for k in (-1, 0, 1):
        o += stroke([(x, y - s * 0.4), (x + k * s * 0.42, y - s * 0.62)], 2.6, t0=0.05, t1=0.6)
    return o


def lime_wheel(x, y, r=26, half=False, tilt=1.0):
    o = ellipse(x, y, r, r * tilt, 3.4) + ellipse(x, y, r * 0.82, r * 0.82 * tilt, 1.4, op=0.7)
    o += wash_ellipse(x, y, r * 0.8, r * 0.8 * tilt, 0.25, 0.5)
    for i in range(8):
        a = i * math.pi / 4
        o += line((x + math.cos(a) * r * 0.12, y + math.sin(a) * r * 0.12 * tilt), (x + math.cos(a) * r * 0.75, y + math.sin(a) * r * 0.75 * tilt), 1.3, op=0.7)
    return o


def wedge(x, y, r=30, ang=0, grey=0.3):
    a = math.radians(ang)
    pts = [(x + r * math.cos(a + t), y + r * math.sin(a + t)) for t in np.linspace(0, math.pi, 10)]
    return wash(poly([(x, y)] + pts), grey, 0.5) + stroke(pts, 4) + line(pts[0], pts[-1], 2.4) + \
        arc(x, y, r * 0.8, r * 0.8, math.degrees(a) + 10, math.degrees(a) + 170, 1.4, op=0.6)


def cinnamon(x, y, L=110, ang=-10):
    a = math.radians(ang); px, py = -math.sin(a) * 9, math.cos(a) * 9
    ex, ey = x + math.cos(a) * L, y + math.sin(a) * L
    o = wash(poly([(x - px, y - py), (ex - px, ey - py), (ex + px, ey + py), (x + px, y + py)]), 0.45, 0.6)
    o += line((x - px, y - py), (ex - px, ey - py), 3.4) + line((x + px, y + py), (ex + px, ey + py), 3.4)
    o += ellipse(ex, ey, 6, 9, 2.4, rot=ang) + arc(ex, ey, 3, 5, 0, 300, 1.4, rot=ang)
    return o


def star_anise(x, y, r=18):
    o = ''
    for i in range(8):
        a = math.radians(i * 45 + R.uniform(-4, 4))
        o += leaf(x, y, math.degrees(a), r, w=r * 0.55, veins=False, fill=0.6)
    return o + dots(x, y, 3, 3, 3, grey=0.95)


def pistachio(x, y, s=14, ang=0):
    return ellipse(x, y, s, s * 0.62, 2.6, rot=ang) + wash_ellipse(x, y, s * 0.7, s * 0.4, 0.45, 0.6) + \
        arc(x, y, s * 0.6, s * 0.3, 200, 330, 1.4, rot=ang)


def blueberry(x, y, r=8):
    return wash_ellipse(x, y, r, r, 0.8, 0.85) + ellipse(x, y, r, r, 1.8) + dots(x, y - r * 0.2, 1.5, 1.5, 1, r=(1, 1.4), grey=0.02, op=1)


def coconut_half(x, y, r=46):
    o = wash(poly([(x - r, y)] + [(x + r * math.cos(a), y + r * 0.9 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)]), 0.7, 0.55)
    o += stroke([(x - r, y)] + [(x + r * math.cos(a), y + r * 0.9 * math.sin(a)) for a in np.linspace(math.pi, 0, 9)][1:-1] + [(x + r, y)], 5.5)
    o += ellipse(x, y, r, r * 0.25, 3) + ellipse(x, y + 1, r * 0.8, r * 0.18, 1.4, op=0.6)
    for i in range(7):
        xx = x - r * 0.8 + i * r * 0.27
        o += line((xx, y + 10), (xx + 3, y + r * 0.75 - abs(xx - x) * 0.5), 1, op=0.5)
    return o


def mint(x, y, n=3, s=24):
    o = ''
    for i in range(n):
        o += leaf(x + R.uniform(-8, 8), y, -90 + (i - (n - 1) / 2) * 38, s, w=s * 0.6, fill=0.35)
    return o


def vanilla(x, y, L=140, ang=-6):
    a = math.radians(ang)
    pts = [(x + math.cos(a) * L * t, y + math.sin(a) * L * t + math.sin(t * 6) * 3) for t in np.linspace(0, 1, 6)]
    return stroke(pts, 6.5, t0=0.06, t1=0.25) + stroke([(p[0], p[1] - 1) for p in pts], 1.2, ink='#fbfaf7', op=0.8, filt=None)


def coffee_bean(x, y, s=11, ang=20):
    return wash_ellipse(x, y, s, s * 0.7, 0.75, 0.8) + ellipse(x, y, s, s * 0.7, 2, rot=ang) + \
        arc(x, y, s * 0.6, s * 0.3, -40, 200, 1.6, rot=ang + 90, ink='#fbfaf7', op=0.9, filt=None)


def ube(x, y, s=48):
    o = wash(poly([(x - s, y), (x - s * 0.6, y - s * 0.42), (x + s * 0.3, y - s * 0.48), (x + s, y - s * 0.1), (x + s * 0.7, y + s * 0.3), (x - s * 0.5, y + s * 0.32)]), 0.62, 0.6)
    o += stroke([(x - s, y), (x - s * 0.6, y - s * 0.42), (x + s * 0.3, y - s * 0.48), (x + s, y - s * 0.1)], 4)
    o += stroke([(x + s, y - s * 0.1), (x + s * 0.7, y + s * 0.3), (x - s * 0.5, y + s * 0.32), (x - s, y)], 4)
    o += stroke([(x + s * 0.95, y - s * 0.1), (x + s * 1.3, y - s * 0.3)], 2, t1=0.7)
    o += dots(x, y - s * 0.05, s * 0.6, s * 0.2, 8, r=(0.7, 1.3), grey=0.95)
    return o


def lemon(x, y, s=34, ang=-15):
    return wash_ellipse(x, y, s, s * 0.72, 0.25, 0.55) + ellipse(x, y, s, s * 0.72, 4, rot=ang) + \
        stroke([(x + s * 0.95, y - s * 0.2), (x + s * 1.15, y - s * 0.32)], 3, t1=0.5) + dots(x - 6, y - 4, s * 0.5, s * 0.3, 6, r=(0.6, 1), grey=0.7)


def pineapple_wedge(x, y, s=40):
    o = wash(poly([(x - s, y), (x + s, y), (x, y + s * 0.8)]), 0.3, 0.55)
    o += stroke([(x - s, y), (x, y + s * 0.8), (x + s, y)], 4) + line((x - s, y), (x + s, y), 5)
    for i in range(4):
        o += leaf(x - 6 + i * 4, y - 2, -100 + i * 22, s * R.uniform(0.7, 1.0), w=8, veins=False)
    return o


def orange_peel(x, y, L=110):
    pts = [(x + t * L, y + math.sin(t * 9) * 12) for t in np.linspace(0, 1, 9)]
    return stroke(pts, 7, t0=0.15, t1=0.3) + stroke([(p[0], p[1] - 2) for p in pts], 1.3, ink='#fbfaf7', op=0.8, filt=None)


def mandarin(x, y, r=36, leafy=True):
    o = wash_ellipse(x, y, r, r * 0.88, 0.35, 0.55) + ellipse(x, y, r, r * 0.88, 4.5)
    o += dots(x + r * 0.2, y + r * 0.1, r * 0.6, r * 0.5, 14, r=(0.6, 1.1), grey=0.7)
    if leafy:
        o += leaf(x + 2, y - r * 0.85, -40, r * 0.8, fill=0.5) + stroke([(x, y - r * 0.85), (x + 3, y - r * 1.05)], 2.6)
    return o


def snow_pine(x, y, L=80):
    o = stroke([(x, y), (x + L, y - L * 0.35)], 3.2)
    for i in range(9):
        t = 0.1 + i * 0.1; px = x + L * t; py = y - L * 0.35 * t
        o += line((px, py), (px + 8, py - 14), 1.5, op=0.85) + line((px, py), (px + 10, py + 10), 1.5, op=0.85)
    return o


def ice_cubes(x, y, n=3):
    o = ''
    for i in range(n):
        xx, yy = x + i * 30 + R.uniform(-4, 4), y + R.uniform(-6, 6)
        s = R.uniform(17, 22); a = math.radians(R.uniform(-20, 20))
        pts = [(xx + s * math.cos(a + k * math.pi / 2) / 1.4, yy + s * math.sin(a + k * math.pi / 2) / 1.4) for k in range(5)]
        o += stroke(pts, 2.2, t0=0.05, t1=0.1, op=0.8)
    return o


def bubbles(x, y, w, h, n=14):
    o = ''
    for _ in range(n):
        o += ellipse(x + R.uniform(-w, w), y + R.uniform(-h, h), r := R.uniform(2, 4.5), r, 1.1, op=0.7)
    return o
