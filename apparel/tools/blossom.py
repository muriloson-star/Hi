"""Plum-blossom bough, embroidery look (satin-stitch petals and bark), for a sweatsuit set.
Original artwork, generated procedurally (no photos, no text). Different from the cherry-blossom
reference on purpose: plum blossoms (round petals, no notch), two-tone blush + ivory flowers, raspberry
centres with long stamens, one big bough on one leg + a small sprig on the other, a sleeve-to-shoulder
bough on the zip hoodie.

Outputs transparent PNG panels in designs/png:
  blossom-pants.png   3100x5050  (covers the flat front of both legs; 5 px per mockup unit)
  blossom-hoodie.png  3600x4240  (covers the flat front incl. sleeves; 4 px per mockup unit)
Panels are laid out on the flat garment; split onto the supplier's cut-and-sew template once chosen."""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'designs', 'png'); os.makedirs(OUT, exist_ok=True)

PINK = dict(inner=(222, 112, 146), outer=(248, 198, 210), edge=(205, 98, 132))
IVORY = dict(inner=(236, 196, 196), outer=(253, 246, 238), edge=(214, 178, 172))
CENTRE, STAMEN, POLLEN = (146, 28, 66), (112, 24, 52), (238, 196, 104)
BARK_DARK = [(88, 58, 42), (104, 70, 50), (74, 48, 36), (122, 86, 60), (96, 64, 46)], (56, 36, 27)     # for light garments
BARK_LIGHT = [(150, 118, 96), (168, 136, 110), (136, 104, 84), (184, 152, 124), (158, 126, 102)], (112, 84, 66)   # for black
BARK, BARK_EDGE = BARK_DARK

def smooth_noise(n, rng, period=40):
    k = n // period + 3
    pts = rng.standard_normal(k); x = np.arange(n) / period
    i0 = np.floor(x).astype(int); f = x - i0; f = f * f * (3 - 2 * f)
    return pts[i0] * (1 - f) + pts[i0 + 1] * f

def catmull(pts, n_per=60):
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = (np.array(P[j], float) for j in (i - 1, i, i + 1, i + 2))
        for t in np.linspace(0, 1, n_per, endpoint=False):
            out.append(.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    out.append(np.array(pts[-1], float))
    return np.array(out)

def resample(path, step=3.0):
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    s = np.arange(0, d[-1], step)
    return np.c_[np.interp(s, d, path[:, 0]), np.interp(s, d, path[:, 1])]

def frames(path):
    t = np.gradient(path, axis=0); t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
    return t, np.c_[-t[:, 1], t[:, 0]]

class Bough:
    def __init__(self, seed, bounds=None, scale=1.0):
        self.bounds = bounds; self.k = scale
        self.rng = np.random.default_rng(seed); self.r = random.Random(seed)
        self.branches = []   # (depth, path, w0, w1)
        self.flowers = []    # (x, y, R, kind, palette)

    def wobble(self, path, amp):
        _, nor = frames(path)
        return path + nor * (smooth_noise(len(path), self.rng, 70) * amp)[:, None]

    def grow(self, path, w0, w1, depth, max_depth=3):
        path = resample(path)
        if depth > 0:
            path = self.wobble(path, 6 + 4 * depth)
        self.branches.append((depth, path, w0, w1))
        tang, nor = frames(path); n = len(path); r = self.r
        # side branches
        if depth < max_depth:
            nb = {0: r.randint(5, 7), 1: r.randint(1, 2), 2: r.randint(0, 1)}[depth]
            for _ in range(nb):
                for _try in range(8):                # keep twigs inside the garment panel
                    i = int(n * r.uniform(.22, .92))
                    side = r.choice((-1, 1))
                    a0 = math.atan2(tang[i, 1], tang[i, 0]) + side * r.uniform(.45, 1.0)
                    L = (n * 3.0) * r.uniform(.22, .42) * (1 - .4 * i / n)
                    pts = [path[i]]; x, y = path[i]; a = a0
                    for _ in range(4):
                        a += r.gauss(0, .25) - side * .08
                        x += math.cos(a) * L / 4; y += math.sin(a) * L / 4; pts.append((x, y))
                    if not self.bounds or all(self.bounds[0] + 160 < px < self.bounds[2] - 160 and self.bounds[1] + 120 < py < self.bounds[3] for px, py in pts):
                        break
                else:
                    continue
                wi = w0 + (w1 - w0) * i / n
                self.grow(catmull(pts, 30), max(wi * .5, 5), max(wi * .18, 3.5), depth + 1, max_depth)
        # blossoms: cluster at the tip + scattered along twigs (more on thin wood)
        base = (110 if depth == 0 else 98) * self.k
        tip = path[-1]
        for _ in range(r.randint(1, 3)):
            self.add_flower(tip[0] + r.gauss(0, base * .6), tip[1] + r.gauss(0, base * .6), base * r.uniform(.8, 1.15))
        self.flowers.append((tip[0] + tang[-1, 0] * base * .6, tip[1] + tang[-1, 1] * base * .6, base * .5, 'bud', None, math.atan2(tang[-1, 1], tang[-1, 0])))
        step = {0: 260, 1: 200, 2: 180, 3: 170}[depth] * self.k
        for i in range(int(n * .3), n - 10, int(step / 3)):
            if r.random() < (.6 if depth == 0 else .7):
                off = nor[i] * r.choice((-1, 1)) * r.uniform(.2, .8) * base
                kind_bud = r.random() < .22
                if kind_bud:
                    self.flowers.append((path[i, 0] + off[0], path[i, 1] + off[1], base * .45, 'bud', None, math.atan2(off[1], off[0])))
                else:
                    self.add_flower(path[i, 0] + off[0], path[i, 1] + off[1], base * r.uniform(.75, 1.1))

    def add_flower(self, x, y, R):
        pal = PINK if self.r.random() < .68 else IVORY
        self.flowers.append((x, y, R, 'flower', pal, self.r.uniform(0, math.tau)))

# --- drawing -----------------------------------------------------------------------------------
def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

def draw_branch(d, path, w0, w1, rng, r):
    n = len(path)
    tang, nor = frames(path)
    w = np.linspace(w0, w1, n) * (1 + .14 * smooth_noise(n, rng, 25))
    L = path + nor * (w / 2)[:, None]; R = path - nor * (w / 2)[:, None]
    d.polygon([tuple(p) for p in np.r_[L, R[::-1]]], fill=BARK[0])
    k = 4                                            # satin-stitch slant
    for i in range(0, n - k, 1):
        d.line([tuple(L[i]), tuple(R[i + k])], fill=r.choice(BARK), width=2)
    d.line([tuple(p) for p in L], fill=BARK_EDGE, width=3)
    d.line([tuple(p) for p in R], fill=BARK_EDGE, width=3)
    # rounded tip
    tx, ty = path[-1]; rr = w[-1] / 2 + 1
    d.ellipse([tx - rr, ty - rr, tx + rr, ty + rr], fill=BARK[1], outline=BARK_EDGE, width=2)
    # a few nodes / lenticels
    for _ in range(int(n / 60)):
        i = r.randrange(n); x, y = path[i]; s = w[i] * .18
        d.ellipse([x - s, y - s * .5, x + s, y + s * .5], fill=BARK_EDGE)

def petal_outline(R, ang, cx, cy, r):
    pts = []
    for s in np.linspace(0, math.tau, 56, endpoint=False):
        ex = .52 * R + .5 * R * math.cos(s); ey = .4 * R * math.sin(s)
        f = min(1.0, max(0.0, ex / R) * 1.7); ey *= .55 + .45 * f       # narrow towards the base
        ex *= 1 + .03 * math.sin(3 * s + r.random())                    # slightly irregular rim
        ca, sa = math.cos(ang), math.sin(ang)
        pts.append((cx + ex * ca - ey * sa, cy + ex * sa + ey * ca))
    return pts

def draw_petal(d, cx, cy, R, ang, pal, r):
    pts = petal_outline(R, ang, cx, cy, r)
    d.polygon(pts, fill=pal['outer'])
    bx, by = cx + math.cos(ang) * R * .1, cy + math.sin(ang) * R * .1
    for j, (px, py) in enumerate(pts):              # satin stitches radiating from the base
        if j % 1: continue
        m = r.uniform(.3, .55)
        mx, my = bx + (px - bx) * m, by + (py - by) * m
        d.line([(bx, by), (mx, my)], fill=lerp(pal['inner'], pal['outer'], r.uniform(0, .35)), width=3)
        d.line([(mx, my), (px, py)], fill=lerp(pal['inner'], pal['outer'], r.uniform(.65, 1)), width=3)
    d.line(pts + [pts[0]], fill=pal['edge'], width=2)

def draw_flower(d, x, y, R, pal, rot, r):
    angs = [rot + k * math.tau / 5 + r.gauss(0, .09) for k in range(5)]
    r.shuffle(angs)
    for a in angs:
        draw_petal(d, x, y, R * r.uniform(.92, 1.06), a, pal, r)
    for _ in range(r.randint(11, 15)):                # stamens
        a = r.uniform(0, math.tau); L = R * r.uniform(.36, .56)
        ex, ey = x + math.cos(a) * L, y + math.sin(a) * L
        d.line([(x, y), (ex, ey)], fill=STAMEN, width=3)
        s = R * .05; d.ellipse([ex - s, ey - s, ex + s, ey + s], fill=POLLEN)
    c = R * .16; d.ellipse([x - c, y - c, x + c, y + c], fill=CENTRE)

def draw_bud(d, x, y, R, ang, r):
    pal = PINK
    pts = []
    for s in np.linspace(0, math.tau, 40, endpoint=False):
        ex, ey = .55 * R * math.cos(s), .42 * R * math.sin(s)
        ca, sa = math.cos(ang), math.sin(ang); pts.append((x + ex * ca - ey * sa, y + ex * sa + ey * ca))
    d.polygon(pts, fill=pal['inner'])
    bx, by = x - math.cos(ang) * R * .5, y - math.sin(ang) * R * .5
    for (px, py) in pts[::1]:
        d.line([(bx, by), (px, py)], fill=lerp(pal['inner'], pal['outer'], r.uniform(.1, .7)), width=3)
    d.line(pts + [pts[0]], fill=pal['edge'], width=2)
    # calyx
    ca, sa = math.cos(ang), math.sin(ang)
    cal = [(bx + (-sa) * R * .3, by + ca * R * .3), (bx + ca * R * .35, by + sa * R * .35), (bx - (-sa) * R * .3, by - ca * R * .3), (bx - ca * R * .2, by - sa * R * .2)]
    d.polygon(cal, fill=BARK[3], outline=BARK_EDGE)

def draw_loose_petal(d, x, y, R, r):
    pal = PINK if r.random() < .7 else IVORY
    draw_petal(d, x, y, R, r.uniform(0, math.tau), pal, r)

def render(name, size, boughs, loose=(), seed=1):
    W, H = size
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = random.Random(seed); rng = np.random.default_rng(seed)
    allb = [b for bo in boughs for b in bo.branches]
    for depth, path, w0, w1 in sorted(allb, key=lambda b: -b[0]):
        draw_branch(d, path, w0, w1, rng, r)
    fl = [f for bo in boughs for f in bo.flowers]
    r.shuffle(fl)
    for (x, y, R, kind, pal, rot) in sorted(fl, key=lambda f: f[3] != 'bud'):   # buds first, flowers on top
        if kind == 'bud': draw_bud(d, x, y, R, rot, r)
        else: draw_flower(d, x, y, R, pal, rot, r)
    for (x, y, R) in loose:
        draw_loose_petal(d, x, y, R, r)
    im.save(os.path.join(OUT, name + '.png'), dpi=(300, 300), optimize=True)
    return im

def compose_bough(seed, P, trunk, twigs, w0, w1, bounds, scale=1.0):
    """Hand-placed trunk + main twigs (art direction), procedural fine twigs and blossoms."""
    b = Bough(seed, bounds=bounds, scale=scale)
    b.grow(catmull([P(*p) for p in trunk]), w0, w1, 0, max_depth=0)
    trunk_path = b.branches[0][1]
    for tw in twigs:
        pts = [P(*p) for p in tw]
        i = int(np.argmin(np.linalg.norm(trunk_path - np.array(pts[0]), axis=1)))
        pts[0] = tuple(trunk_path[i])              # root each twig exactly on the trunk's centre line
        b.grow(catmull(pts), w0 * .36, 6, 1, max_depth=2)
    return b

def pants(suffix=''):
    s, ox = 5, 140                                    # 5 px per mockup unit, canvas starts at x=140
    P = lambda x, y: ((x - ox) * s, y * s)
    W, H = (760 - ox) * s, 1010 * s
    big = compose_bough(7, P,
        [(705, 1010), (690, 880), (650, 740), (612, 620), (592, 500), (600, 380), (628, 262), (612, 150), (590, 70)],
        [[(652, 745), (600, 708), (548, 696), (505, 664)],
         [(616, 636), (664, 600), (704, 570), (722, 522)],
         [(594, 520), (548, 472), (514, 420), (500, 356)],
         [(601, 400), (648, 368), (690, 332), (708, 284)],
         [(626, 282), (582, 244), (536, 222)]],
        64, 16, (P(455, 0)[0], 0, W, H))
    small = compose_bough(19, P,
        [(172, 1010), (196, 905), (226, 805), (238, 705), (226, 640)],
        [[(208, 858), (262, 818), (318, 802)], [(232, 760), (196, 712), (176, 660)]],
        40, 12, (0, 0, P(432, 0)[0], H))
    loose = [(*P(x, y), 52) for x, y in ((505, 560), (548, 800), (330, 600), (400, 860), (690, 110), (350, 380))]
    return render('blossom-pants' + suffix, (W, H), [big, small], loose, seed=3)

def hoodie(suffix=''):
    s, oy = 4, -60                                    # 4 px per unit, canvas starts at y=-60
    P = lambda x, y: (x * s, (y - oy) * s)
    big = compose_bough(31, P,
        [(842, 885), (816, 720), (790, 560), (766, 400), (746, 262), (722, 168), (690, 120)],
        [[(800, 640), (742, 602), (692, 612)],
         [(770, 432), (720, 384), (662, 362), (612, 384)],
         [(749, 282), (690, 242), (622, 252), (566, 300), (530, 362)],
         [(726, 186), (766, 150), (812, 140)]],
        48, 14, (P(470, 0)[0], P(0, 90)[1], 900 * s, 1060 * s), scale=.82)
    loose = [(*P(x, y), 42) for x, y in ((540, 450), (610, 520), (500, 600), (680, 700))]
    return render('blossom-hoodie' + suffix, (900 * s, 1060 * s), [big], loose, seed=5)

if __name__ == '__main__':
    for suffix, bark in (('', BARK_DARK), ('-black', BARK_LIGHT)):
        BARK, BARK_EDGE = bark
        pants(suffix); hoodie(suffix)
    print('ok')
