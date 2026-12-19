"""Sumi-e style brush toolkit: returns SVG fragments (viewBox 600x480)."""
import math, random
import numpy as np

INK = '#111111'
WSCALE = 1.45
R = random.Random(1)


def seed(s):
    R.seed(s)


def _catmull(pts, n=14):
    P = np.array(pts, float)
    if len(P) < 3:
        t = np.linspace(0, 1, n * 2)[:, None]
        return P[0] * (1 - t) + P[-1] * t
    P = np.vstack([P[0], P, P[-1]])
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    out.append(P[-2])
    return np.array(out)


def stroke(pts, w=6, t0=0.18, t1=0.35, ink=INK, op=0.93, jitter=0.12, press=None, filt='brush'):
    """Brush stroke along pts. Width tapers in at the start (t0) and lifts off at the end (t1)."""
    C = _catmull(pts)
    n = len(C)
    d = np.gradient(C, axis=0)
    L = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    N = np.stack([-d[:, 1] / L, d[:, 0] / L], 1)
    s = np.linspace(0, 1, n)
    prof = np.ones(n)
    if t0 > 0:
        prof = np.minimum(prof, np.clip(s / t0, 0, 1) ** 0.6)
    if t1 > 0:
        prof = np.minimum(prof, np.clip((1 - s) / t1, 0, 1) ** 0.8)
    if press is None:
        press = [R.uniform(0.75, 1.05), R.uniform(1.0, 1.3), R.uniform(0.7, 1.1)]
    prof = prof * np.interp(s, np.linspace(0, 1, len(press)), press)
    w = w * WSCALE
    wob = np.array([1 + R.uniform(-jitter, jitter) for _ in range(n)])
    wob = np.convolve(wob, np.ones(5) / 5, mode='same')
    hw = (w / 2) * np.maximum(prof * wob, 0.04)
    A = C + N * hw[:, None]
    B = C - N * hw[:, None]
    poly = np.vstack([A, B[::-1]])
    dpath = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in poly) + 'Z'
    f = f' filter="url(#{filt})"' if filt else ''
    return f'<path d="{dpath}" fill="{ink}" fill-opacity="{op}"{f}/>'


def line(p, q, w=4, **k):
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    return stroke([p, (mx + R.uniform(-1, 1), my + R.uniform(-1, 1)), q], w, **k)


def arc(cx, cy, rx, ry, a0, a1, w=5, rot=0, **k):
    pts = []
    for i in range(18):
        a = math.radians(a0 + (a1 - a0) * i / 17)
        x, y = rx * math.cos(a), ry * math.sin(a)
        r = math.radians(rot)
        pts.append((cx + x * math.cos(r) - y * math.sin(r), cy + x * math.sin(r) + y * math.cos(r)))
    return stroke(pts, w, **k)


def ellipse(cx, cy, rx, ry, w=4, start=None, rot=0, gap=14, **k):
    """Hand-drawn ellipse: one stroke, small gap/overlap like a brush rim."""
    a0 = R.uniform(0, 360) if start is None else start
    return arc(cx, cy, rx, ry, a0, a0 + 360 - gap + R.uniform(-6, 10), w, rot=rot, **k)


def wash(d, grey=0.5, op=0.55, filt='wash'):
    g = int(255 * (1 - grey))
    col = f'#{g:02x}{g:02x}{g:02x}'
    return f'<path d="{d}" fill="{col}" fill-opacity="{op}" filter="url(#{filt})"/>'


def wash_ellipse(cx, cy, rx, ry, grey=0.5, op=0.55, filt='wash'):
    g = int(255 * (1 - grey))
    col = f'#{g:02x}{g:02x}{g:02x}'
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity="{op}" filter="url(#{filt})"/>'


def poly(pts):
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'


def dots(cx, cy, rx, ry, n, r=(1.2, 2.6), grey=0.9, op=0.85):
    out = []
    for _ in range(n):
        a = R.uniform(0, 2 * math.pi); t = math.sqrt(R.uniform(0, 1))
        x, y = cx + rx * t * math.cos(a), cy + ry * t * math.sin(a)
        rr = R.uniform(*r)
        g = int(255 * (1 - grey))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="#{g:02x}{g:02x}{g:02x}" fill-opacity="{op}"/>')
    return ''.join(out)


def splatter(cx, cy, spread=40, n=5):
    return dots(cx, cy, spread, spread * 0.6, n, r=(0.8, 2.2), grey=0.92, op=0.8)


def leaf(x, y, ang, L, w=None, veins=True, fill=0.0):
    """Tea leaf: two brush strokes meeting at the tip + midrib; optional wash fill."""
    w = w or L * 0.38
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    px, py = -uy, ux
    tip = (x + ux * L, y + uy * L)
    m1 = (x + ux * L * 0.45 + px * w / 2, y + uy * L * 0.45 + py * w / 2)
    m2 = (x + ux * L * 0.45 - px * w / 2, y + uy * L * 0.45 - py * w / 2)
    out = ''
    if fill:
        out += wash(poly(_catmull([(x, y), m1, tip, m2, (x, y)], 6)), fill, 0.6)
    out += stroke([(x, y), m1, tip], max(1.6, L * 0.06), t0=0.1, t1=0.4)
    out += stroke([(x, y), m2, tip], max(1.4, L * 0.05), t0=0.1, t1=0.4, op=0.85)
    if veins:
        out += stroke([(x, y), (x + ux * L * 0.85, y + uy * L * 0.85)], max(0.9, L * 0.025), t0=0.05, t1=0.5, op=0.8)
    return out


def sprig(x, y, ang=-80, L=90, n=4, flower=False):
    """Camellia sinensis sprig: brush stem with alternating leaves (and a bud/flower)."""
    a = math.radians(ang)
    pts = [(x + math.cos(a) * L * t + math.sin(t * 3) * 4, y + math.sin(a) * L * t) for t in np.linspace(0, 1, 5)]
    out = stroke(pts, 3.2, t0=0.05, t1=0.5)
    for i in range(n):
        t = 0.3 + 0.65 * i / max(1, n - 1)
        px = x + math.cos(a) * L * t; py = y + math.sin(a) * L * t
        side = 1 if i % 2 else -1
        out += leaf(px, py, ang + side * R.uniform(40, 62), L * R.uniform(0.32, 0.42), fill=R.choice([0, 0.35]))
    if flower:
        fx, fy = x + math.cos(a) * L * 1.02, y + math.sin(a) * L * 1.02
        out += camellia(fx, fy, 11)
    return out


def camellia(cx, cy, r):
    out = ''
    for i in range(5):
        a = math.radians(i * 72 + R.uniform(-8, 8) - 90)
        out += arc(cx + math.cos(a) * r * 0.55, cy + math.sin(a) * r * 0.55, r * 0.55, r * 0.5, i * 72 - 150, i * 72 + 40, 1.6, t0=0.1, t1=0.3)
    out += dots(cx, cy, r * 0.3, r * 0.3, 9, r=(0.7, 1.3), grey=0.95)
    return out


def seal(x, y, s=26, ch='茶'):
    """Small hanko seal in the corner: dark square, character reversed out in paper colour."""
    rot = R.uniform(-3, 3)
    return (f'<g transform="translate({x},{y}) rotate({rot:.1f})">'
            f'<rect x="0" y="0" width="{s}" height="{s}" rx="2.5" fill="#2b2b2b" filter="url(#seal)"/>'
            f'<text x="{s/2}" y="{s*0.76}" font-family="NSJP" font-size="{s*0.7}" text-anchor="middle" fill="#fbfaf7">{ch}</text></g>')


def ground(cx, y, half, w=2.6):
    x0 = cx - half * R.uniform(0.9, 1.1); x1 = cx + half * R.uniform(0.9, 1.1)
    return stroke([(x0, y + R.uniform(-1, 1)), ((x0 + x1) / 2, y + R.uniform(-1.5, 1.5)), (x1, y)], w, t0=0.25, t1=0.45, op=0.7)


def shadow(cx, y, rx, ry=7):
    return wash_ellipse(cx, y, rx, ry, 0.35, 0.35)


DEFS = """<defs>
<filter id="brush" x="-5%" y="-5%" width="110%" height="110%">
 <feTurbulence type="fractalNoise" baseFrequency="0.045" numOctaves="2" seed="3" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="2.6" xChannelSelector="R" yChannelSelector="G" result="d"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="1" seed="9" result="g"/>
 <feColorMatrix in="g" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -0.9 1.55" result="ga"/>
 <feComposite in="d" in2="ga" operator="in"/>
</filter>
<filter id="wash" x="-15%" y="-15%" width="130%" height="130%">
 <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed="5" result="n"/>
 <feDisplacementMap in="SourceGraphic" in2="n" scale="9" xChannelSelector="R" yChannelSelector="G" result="d"/>
 <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="11" result="m"/>
 <feColorMatrix in="m" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 0.7 0.5" result="ma"/>
 <feComposite in="d" in2="ma" operator="in" result="c"/>
 <feGaussianBlur in="c" stdDeviation="1.1"/>
</filter>
<filter id="seal"><feTurbulence type="fractalNoise" baseFrequency="0.35" numOctaves="2" seed="2" result="n"/>
 <feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -2.2 2.0" result="a"/>
 <feComposite in="SourceGraphic" in2="a" operator="in"/></filter>
</defs>"""


def svg(inner, w=600, h=480):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
            f'{DEFS}{inner}</svg>')


def drybrush(pts, w=30, n=16, grey=0.85, op=0.55):
    """Broad dry-brush stroke: many bristle streaks that break up toward the end."""
    C = _catmull(pts)
    d = np.gradient(C, axis=0)
    L = np.hypot(d[:, 0], d[:, 1]) + 1e-9
    N = np.stack([-d[:, 1] / L, d[:, 0] / L], 1)
    g = int(255 * (1 - grey)); col = f'#{g:02x}{g:02x}{g:02x}'
    out = ''
    for i in range(n):
        off = (i / (n - 1) - 0.5) * w
        end = R.uniform(0.55, 1.0)
        start = R.uniform(0, 0.08)
        k0, k1 = int(start * len(C)), max(int(end * len(C)), int(start * len(C)) + 4)
        P = C[k0:k1] + N[k0:k1] * off
        if len(P) < 4:
            continue
        idx = np.linspace(0, len(P) - 1, 6).astype(int)
        out += stroke([tuple(P[j]) for j in idx], R.uniform(1.2, 3.2) / WSCALE, t0=0.05, t1=0.5,
                      ink=col, op=op * R.uniform(0.6, 1.0), jitter=0.3, filt=None)
    return out


def enso(cx, cy, r, grey=0.8, w=26):
    a0 = R.uniform(-140, -60)
    pts = [(cx + r * math.cos(math.radians(a0 + t)), cy + r * math.sin(math.radians(a0 + t))) for t in range(0, 330, 22)]
    return drybrush(pts, w, 18, grey, 0.45)


def moon(cx, cy, r, grey=0.25):
    return wash_ellipse(cx, cy, r, r, grey, 0.5)


def swash(x0, y, L, grey=0.7, w=36):
    return drybrush([(x0, y + 6), (x0 + L * 0.5, y - 4), (x0 + L, y + 2)], w, 20, grey, 0.4)


def bamboo_leaves(x, y, s=1.0):
    o = stroke([(x, y), (x + 30 * s, y - 60 * s), (x + 48 * s, y - 130 * s)], 3, op=0.5)
    for i, (a, L) in enumerate([(-150, 70), (-120, 80), (-30, 75), (-160, 60)]):
        py = y - (30 + i * 25) * s; px = x + (15 + i * 9) * s
        o += stroke([(px, py), (px + math.cos(math.radians(a)) * L * s * 0.5, py + math.sin(math.radians(a)) * L * s * 0.5 - 4), (px + math.cos(math.radians(a)) * L * s, py + math.sin(math.radians(a)) * L * s)],
                    11, t0=0.25, t1=0.6, ink='#777777', op=0.45, filt='brush')
    return o
