"""Drop 01 v3: text-free graphic prints, chosen from 2026 trend signals
(nature/outdoor, gothic & tattoo florals, Y2K chrome, gorpcore topo lines, riso wildflowers).
All artwork is original and generated here. No fonts, no brand names on garments.
Each design is written twice: -dark (for light garments) and -light (for dark garments)."""
import math, os, random
import numpy as np
from skimage import measure

OUT = os.path.join(os.path.dirname(__file__), '..', 'designs'); os.makedirs(OUT, exist_ok=True)
GRAIN = '''<filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves="3" seed="11" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -10 0 0 0 7.6" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'''

def svg(w, h, body, defs="", grain=True):
    g = f'<g filter="url(#g)">{body}</g>' if grain else body
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{GRAIN}{defs}</defs>{g}</svg>'

def save(name, s):
    open(os.path.join(OUT, name + '.svg'), 'w').write(s)

def P(pts, close=False):
    d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    return d + (" Z" if close else "")

# ---------------------------------------------------------------- 1. CHROME BLOOM (Y2K)
CHROME = [(0, "#ffffff"), (.18, "#d7dce3"), (.36, "#7d8591"), (.47, "#f4f6f9"), (.58, "#3b414b"), (.74, "#b9c0ca"), (1, "#ffffff")]
def chrome_defs(n=12):
    out = []
    for i in range(n):
        a = i * 360 / n
        stops = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in CHROME)
        out.append(f'<linearGradient id="c{i}" gradientTransform="rotate({a + 35} .5 .5)">{stops}</linearGradient>')
    out.append('<radialGradient id="cc" cx=".38" cy=".35" r=".75"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="#cfd5dd"/>'
               '<stop offset=".6" stop-color="#4a515c"/><stop offset=".8" stop-color="#e6eaef"/><stop offset="1" stop-color="#5d6570"/></radialGradient>')
    return "".join(out)

def petal_path(L, W):
    # teardrop petal pointing up from origin, rounded tip
    return (f"M0,0 C{-W*.9:.0f},{-L*.25:.0f} {-W:.0f},{-L*.78:.0f} 0,{-L:.0f} "
            f"C{W:.0f},{-L*.78:.0f} {W*.9:.0f},{-L*.25:.0f} 0,0 Z")

def bloom(cx, cy, R, n, line, lw, gid0=0, ngrad=12):
    L, W = R, R * (0.42 if n >= 8 else 0.55)
    out = []
    for i in range(n):
        a = i * 360 / n
        out.append(f'<path d="{petal_path(L, W)}" transform="translate({cx},{cy}) rotate({a})" fill="url(#c{(gid0+i) % ngrad})" stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"/>')
        # specular streak
        out.append(f'<path d="M{-W*.25:.0f},{-L*.3:.0f} Q{-W*.42:.0f},{-L*.62:.0f} {-W*.12:.0f},{-L*.86:.0f}" transform="translate({cx},{cy}) rotate({a})" fill="none" stroke="#ffffff" stroke-width="{lw*1.1:.0f}" stroke-linecap="round" opacity=".9"/>')
    r = R * .26
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r:.0f}" fill="url(#cc)" stroke="{line}" stroke-width="{lw}"/>')
    out.append(f'<ellipse cx="{cx-r*.3:.0f}" cy="{cy-r*.35:.0f}" rx="{r*.32:.0f}" ry="{r*.18:.0f}" fill="#ffffff" transform="rotate(-30 {cx-r*.3:.0f} {cy-r*.35:.0f})"/>')
    return "".join(out)

def sparkle(cx, cy, s, fill, line, lw):
    d = f"M{cx},{cy-s} Q{cx+s*.12},{cy-s*.12} {cx+s},{cy} Q{cx+s*.12},{cy+s*.12} {cx},{cy+s} Q{cx-s*.12},{cy+s*.12} {cx-s},{cy} Q{cx-s*.12},{cy-s*.12} {cx},{cy-s} Z"
    return f'<path d="{d}" fill="{fill}" stroke="{line}" stroke-width="{lw}" stroke-linejoin="round"/>'

def chrome_bloom(line):
    W, H = 3600, 4000
    b = (bloom(1700, 1900, 1250, 8, line, 26)
         + bloom(2850, 3250, 520, 6, line, 20, 3)
         + bloom(700, 3420, 360, 5, line, 16, 7)
         + sparkle(3050, 700, 260, "url(#c2)", line, 16) + sparkle(520, 900, 170, "url(#c5)", line, 12)
         + sparkle(3250, 2200, 120, "url(#c9)", line, 10) + sparkle(1500, 3700, 140, "url(#c4)", line, 10))
    return svg(W, H, b, chrome_defs(), grain=False)

def chrome_chest(line):
    W, H = 1200, 1200
    return svg(W, H, bloom(600, 620, 520, 8, line, 14) + sparkle(1060, 150, 110, "url(#c2)", line, 8), chrome_defs(), grain=False)

# ---------------------------------------------------------------- 2. SUNSET PEAKS (retro outdoor)
EARTH = {"sun": "#E0A53B", "rust": "#B4532A", "clay": "#D27A3E", "olive": "#5F6B3B", "pine": "#2F3D2E"}

def ridge(seed, x0, x1, base, peaks, jag=60, step=40):
    r = random.Random(seed); pts = []
    for x in range(x0, x1 + 1, step):
        y = base
        for px, ph, pw in peaks:
            y = min(y, base - ph * max(0, 1 - abs(x - px) / pw))
        y += r.uniform(-jag, jag) * (0.3 if y > base - 50 else 1)
        pts.append((x, y))
    return pts

def sunset_peaks(ink, frame_fill):
    W, H = 3600, 4200
    cx, top, bot, half = 1800, 500, 3700, 1300   # arch window
    arch = f"M{cx-half},{bot} L{cx-half},{top+half} A{half},{half} 0 0 1 {cx+half},{top+half} L{cx+half},{bot} Z"
    sun_r, sun_y = 720, 1950
    bands = "".join(f'<rect x="{cx-sun_r}" y="{sun_y + 80 + i*120 + i*i*6}" width="{2*sun_r}" height="{30+i*14}" fill="{frame_fill}"/>' for i in range(6))
    m1 = ridge(4, cx-half, cx+half, 3000, [(1250, 1100, 650), (2050, 1350, 700), (2700, 900, 600)], 50)
    m2 = ridge(9, cx-half, cx+half, 3350, [(800, 900, 700), (1700, 700, 600), (2600, 1000, 700)], 40)
    m3 = ridge(2, cx-half, cx+half, 3700, [(1200, 550, 900), (2500, 650, 800)], 30)
    poly = lambda pts, c: f'<path d="{P(pts)} L{cx+half},{bot} L{cx-half},{bot} Z" fill="{c}"/>'
    snow = []
    for px, ph, pw in [(2050, 1350, 700), (1250, 1100, 650)]:
        yk = 3000 - ph; d = pw * .22
        snow.append(f'<path d="M{px},{yk-10} L{px+d},{yk+ph*.22} L{px+d*.45},{yk+ph*.17} L{px+d*.1},{yk+ph*.26} L{px-d*.4},{yk+ph*.16} L{px-d},{yk+ph*.22} Z" fill="#F1E8D6"/>')
    birds = "".join(f'<path d="M{x},{y} q{s*.5},{-s*.45} {s},0 q{s*.5},{-s*.45} {s},0" fill="none" stroke="{ink}" stroke-width="18" stroke-linecap="round"/>' for x, y, s in [(1050, 1250, 90), (1230, 1150, 70), (2350, 1080, 80)])
    body = (f'<clipPath id="ac"><path d="{arch}"/></clipPath><path d="{arch}" fill="{frame_fill}"/>'
            f'<g clip-path="url(#ac)"><circle cx="{cx}" cy="{sun_y}" r="{sun_r}" fill="{EARTH["sun"]}"/>{bands}'
            + poly(m1, EARTH["rust"]) + "".join(snow) + poly(m2, EARTH["olive"]) + poly(m3, EARTH["pine"]) + birds + '</g>'
            f'<path d="{arch}" fill="none" stroke="{ink}" stroke-width="44"/>'
            f'<path d="M{cx-half-120},{bot+150} L{cx+half+120},{bot+150}" stroke="{ink}" stroke-width="30"/>'
            + "".join(f'<circle cx="{cx + k*220}" cy="{bot+330}" r="26" fill="{EARTH["rust"]}"/>' for k in (-1, 0, 1)))
    return svg(W, H, body)

def sunset_chest(ink, frame_fill):
    W, H = 1200, 1200
    cx, r = 600, 500
    m = ridge(5, 100, 1100, 900, [(450, 520, 330), (760, 380, 300)], 20, 25)
    body = (f'<clipPath id="cc1"><circle cx="{cx}" cy="600" r="{r}"/></clipPath><circle cx="{cx}" cy="600" r="{r}" fill="{frame_fill}"/>'
            f'<g clip-path="url(#cc1)"><circle cx="{cx}" cy="560" r="260" fill="{EARTH["sun"]}"/>'
            + "".join(f'<rect x="300" y="{600+i*60}" width="600" height="{14+i*6}" fill="{frame_fill}"/>' for i in range(4))
            + f'<path d="{P(m)} L1100,1200 L100,1200 Z" fill="{EARTH["rust"]}"/>'
            + f'<path d="{P(ridge(8,100,1100,1050,[(300,260,300),(900,300,320)],15,25))} L1100,1200 L100,1200 Z" fill="{EARTH["pine"]}"/></g>'
            f'<circle cx="{cx}" cy="600" r="{r}" fill="none" stroke="{ink}" stroke-width="30"/>')
    return svg(W, H, body)

# ---------------------------------------------------------------- 3. GOTHIC ROSE (tattoo flash)
def leaf(x, y, L, ang, ink, fill, lw):
    w = L * .38
    d = f"M0,0 C{w},{-L*.2:.0f} {w*.9:.0f},{-L*.75:.0f} 0,{-L} C{-w*.9:.0f},{-L*.75:.0f} {-w},{-L*.2:.0f} 0,0 Z"
    veins = "".join(f'<path d="M0,{-L*t:.0f} L{s*w*.55:.0f},{-L*(t+.14):.0f}" stroke="{ink}" stroke-width="{lw*.5:.0f}" stroke-linecap="round"/>' for t in (.25, .45, .65) for s in (-1, 1))
    return (f'<g transform="translate({x},{y}) rotate({ang})"><path d="{d}" fill="{fill}" stroke="{ink}" stroke-width="{lw}" stroke-linejoin="round"/>'
            f'<path d="M0,0 L0,{-L*.92:.0f}" stroke="{ink}" stroke-width="{lw*.6:.0f}"/>{veins}</g>')

def rose_head(cx, cy, R, ink, red, shade, lw):
    """Top-down tattoo rose: crescent petals spiralling out from a tight centre, drawn outside-in."""
    sq = .86  # slight perspective squash
    def pt(r, a): return (cx + r*math.cos(a), cy + r*math.sin(a)*sq)
    parts = []
    N = 11
    for k in reversed(range(N)):
        r = R * (0.16 + 0.84 * (k / (N - 1)) ** 1.15)
        a0 = math.radians(k * 137.5 - 90)
        span = math.radians(150 + 60 * (k / (N - 1)))
        o = [pt(r, a0 + span * i / 24) for i in range(25)]
        # wavy outer lip
        o = [(x + math.cos(a0 + span*i/24) * r * .035 * math.sin(i * .9), y + math.sin(a0 + span*i/24) * r * .035 * math.sin(i * .9)) for i, (x, y) in enumerate(o)]
        mid = a0 + span / 2
        ix, iy = pt(r * .45, mid)
        d = P(o) + f" Q{ix:.0f},{iy:.0f} {o[0][0]:.0f},{o[0][1]:.0f} Z"
        parts.append(f'<path d="{d}" fill="{red}" stroke="{ink}" stroke-width="{lw}" stroke-linejoin="round"/>')
        # shadow inside petal cup
        sx, sy = pt(r * .62, mid); e0 = pt(r * .86, a0 + span * .18); e1 = pt(r * .86, a0 + span * .82)
        parts.append(f'<path d="M{e0[0]:.0f},{e0[1]:.0f} Q{sx:.0f},{sy:.0f} {e1[0]:.0f},{e1[1]:.0f}" fill="none" stroke="{shade}" stroke-width="{lw*1.6:.0f}" stroke-linecap="round" opacity=".9"/>')
        # whip-shade ticks on the outer half
        if k > 2:
            for j in range(4):
                aa = a0 + span * (.3 + j * .13)
                p0 = pt(r * .96, aa); p1 = pt(r * .8, aa)
                parts.append(f'<path d="M{p0[0]:.0f},{p0[1]:.0f} L{p1[0]:.0f},{p1[1]:.0f}" stroke="{ink}" stroke-width="{lw*.45:.0f}" stroke-linecap="round"/>')
    # centre bud spiral
    sp = [pt(R * .16 * (1 - t / 900), math.radians(t)) for t in range(0, 720, 15)]
    parts.append(f'<path d="{P(sp)}" fill="none" stroke="{ink}" stroke-width="{lw*.8:.0f}" stroke-linecap="round"/>')
    # highlights
    h0, h1, h2 = pt(R*.9, math.radians(200)), pt(R*.95, math.radians(222)), pt(R*.9, math.radians(244))
    parts.append(f'<path d="M{h0[0]:.0f},{h0[1]:.0f} Q{h1[0]:.0f},{h1[1]:.0f} {h2[0]:.0f},{h2[1]:.0f}" fill="none" stroke="#F3E9DA" stroke-width="{lw*.9:.0f}" stroke-linecap="round" opacity=".85"/>')
    return "".join(parts)

def stem(pts_ctrl, ink, green, lw, thorns):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts_ctrl
    d = f"M{x0},{y0} C{x1},{y1} {x2},{y2} {x3},{y3}"
    out = [f'<path d="{d}" fill="none" stroke="{ink}" stroke-width="{lw*3.2:.0f}" stroke-linecap="round"/>',
           f'<path d="{d}" fill="none" stroke="{green}" stroke-width="{lw*1.6:.0f}" stroke-linecap="round"/>']
    def bez(t):
        mt = 1 - t
        return (mt**3*x0 + 3*mt*mt*t*x1 + 3*mt*t*t*x2 + t**3*x3, mt**3*y0 + 3*mt*mt*t*y1 + 3*mt*t*t*y2 + t**3*y3)
    for i, tt in enumerate(thorns):
        x, y = bez(tt); xa, ya = bez(tt + .01); a = math.atan2(ya - y, xa - x)
        sgn = 1 if i % 2 else -1; nx, ny = -math.sin(a) * sgn, math.cos(a) * sgn
        tip = (x + nx * lw * 4 - math.cos(a) * lw * 2.5, y + ny * lw * 4 - math.sin(a) * lw * 2.5)
        b1 = (x + math.cos(a) * lw * 1.8, y + math.sin(a) * lw * 1.8); b2 = (x - math.cos(a) * lw * 1.8, y - math.sin(a) * lw * 1.8)
        out.append(f'<path d="M{b1[0]:.0f},{b1[1]:.0f} L{tip[0]:.0f},{tip[1]:.0f} L{b2[0]:.0f},{b2[1]:.0f} Z" fill="{ink}"/>')
    return "".join(out), bez

def gothic_rose(ink, red="#9E1B22", shade="#3A0B0E", green="#2F4A32", extra="#F3E9DA"):
    W, H = 3600, 4400
    lw = 34
    st, bez = stem([(1800, 2350), (1620, 2900), (2050, 3400), (1780, 4150)], ink, green, lw, [.15, .3, .45, .6, .75, .88])
    lx, ly = bez(.38); rx, ry = bez(.62)
    body = (st + leaf(lx, ly, 820, -62, ink, green, lw) + leaf(rx, ry, 760, 58, ink, green, lw)
            + leaf(*bez(.84), 560, -40, ink, green, lw)
            + rose_head(1800, 1650, 930, ink, red, shade, lw))
    # radiating flash lines + dots (tattoo flash framing)
    for k in range(18):
        a = math.radians(-170 + k * 160 / 17)
        r0, r1 = 1350, 1350 + (180 if k % 2 else 300)
        body += f'<path d="M{1800+r0*math.cos(a):.0f},{1550+r0*math.sin(a):.0f} L{1800+r1*math.cos(a):.0f},{1550+r1*math.sin(a):.0f}" stroke="{ink}" stroke-width="22" stroke-linecap="round"/>'
    for x, y, r in [(520, 2500, 40), (3080, 2500, 40), (640, 2780, 24), (2960, 2780, 24)]:
        body += f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ink}"/>'
    return svg(W, H, body)

def rose_chest(ink, red="#9E1B22", shade="#3A0B0E", green="#2F4A32"):
    W, H = 1200, 1200
    lw = 16
    st, bez = stem([(600, 820), (560, 950), (650, 1050), (590, 1180)], ink, green, lw, [.3, .65])
    return svg(W, H, st + leaf(*bez(.45), 260, -60, ink, green, lw) + leaf(*bez(.7), 240, 55, ink, green, lw) + rose_head(600, 560, 400, ink, red, shade, lw))

# ---------------------------------------------------------------- 4. TOPO PEAK (gorpcore)
def heightmap(n=420, seed=3):
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:n, 0:n] / n
    z = (1.00 * np.exp(-(((x-.47)/.17)**2 + ((y-.42)/.2)**2))
         + .62 * np.exp(-(((x-.70)/.13)**2 + ((y-.62)/.15)**2))
         + .45 * np.exp(-(((x-.28)/.14)**2 + ((y-.70)/.12)**2))
         + .25 * np.exp(-(((x-.78)/.10)**2 + ((y-.25)/.10)**2)))
    # smooth multi-octave noise for natural wobble
    for f, a in [(4, .09), (8, .045), (16, .02)]:
        g = rng.standard_normal((f + 1, f + 1))
        gi = np.interp(np.linspace(0, f, n), np.arange(f + 1), np.arange(f + 1))
        # bilinear upsample
        i0 = np.floor(gi).astype(int).clip(0, f - 1); fr = gi - i0
        row = g[i0][:, i0] * (1 - fr)[None, :] + g[i0][:, i0 + 1] * fr[None, :]
        row2 = g[i0 + 1][:, i0] * (1 - fr)[None, :] + g[i0 + 1][:, i0 + 1] * fr[None, :]
        z += a * (row * (1 - fr)[:, None] + row2 * fr[:, None])
    return z

def topo(ink, acc, size=3200, levels=34, circle=True, lw=14):
    z = heightmap()
    n = z.shape[0]; s = size / n
    lv = np.linspace(z.min() + .08, z.max() - .01, levels)
    paths = []
    for i, L in enumerate(lv):
        for c in measure.find_contours(z, L):
            if len(c) < 12: continue
            pts = [(p[1] * s, p[0] * s) for p in c[::2]]
            major = i % 5 == 4
            col = acc if i == levels - 6 else ink
            paths.append(f'<path d="{P(pts)}" fill="none" stroke="{col}" stroke-width="{lw*(2.1 if major or col==acc else 1):.0f}" stroke-linejoin="round" stroke-linecap="round"/>')
    pk = np.unravel_index(np.argmax(z), z.shape); px, py = pk[1] * s, pk[0] * s
    mark = (f'<path d="M{px-70},{py} L{px+70},{py} M{px},{py-70} L{px},{py+70}" stroke="{acc}" stroke-width="{lw*2.4:.0f}" stroke-linecap="round"/>'
            f'<circle cx="{px}" cy="{py}" r="120" fill="none" stroke="{acc}" stroke-width="{lw*1.8:.0f}"/>')
    return "".join(paths), mark, size

def topo_peak(ink, acc):
    W, H = 3600, 4000
    lines, mark, size = topo(ink, acc)
    ox, oy = (W - size) / 2, 250
    c = size / 2
    ticks = "".join(f'<path d="M{ox + c + (c+40)*math.cos(math.radians(a)):.0f},{oy + c + (c+40)*math.sin(math.radians(a)):.0f} L{ox + c + (c+(120 if a % 90 == 0 else 80))*math.cos(math.radians(a)):.0f},{oy + c + (c+(120 if a % 90 == 0 else 80))*math.sin(math.radians(a)):.0f}" stroke="{ink}" stroke-width="{26 if a % 90 == 0 else 14}"/>' for a in range(0, 360, 10))
    body = (f'<clipPath id="tc"><circle cx="{c}" cy="{c}" r="{c-10}"/></clipPath>'
            f'<g transform="translate({ox},{oy})"><g clip-path="url(#tc)">{lines}{mark}</g>'
            f'<circle cx="{c}" cy="{c}" r="{c}" fill="none" stroke="{ink}" stroke-width="40"/></g>{ticks}'
            f'<path d="M{W/2},{oy+size+150} L{W/2-70},{oy+size+330} L{W/2},{oy+size+290} L{W/2+70},{oy+size+330} Z" fill="{acc}"/>')
    return svg(W, H, body)

def topo_chest(ink, acc):
    W, H = 1200, 1200
    lines, mark, size = topo(ink, acc, size=1100, levels=18, lw=7)
    c = size / 2
    return svg(W, H, f'<g transform="translate(50,50)"><clipPath id="tc2"><circle cx="{c}" cy="{c}" r="{c-6}"/></clipPath><g clip-path="url(#tc2)">{lines}{mark}</g><circle cx="{c}" cy="{c}" r="{c}" fill="none" stroke="{ink}" stroke-width="22"/></g>')

# ---------------------------------------------------------------- 5. WILD BLOOM (riso two-tone wildflowers)
def daisy(x, y, r, c1, c2):
    pet = "".join(f'<ellipse cx="{x}" cy="{y-r*.55:.0f}" rx="{r*.17:.0f}" ry="{r*.48:.0f}" fill="{c1}" transform="rotate({i*360/13:.1f} {x} {y})"/>' for i in range(13))
    return pet + f'<circle cx="{x}" cy="{y}" r="{r*.24:.0f}" fill="{c2}"/>'

def poppy(x, y, r, c1, c2):
    pet = "".join(f'<circle cx="{x + r*.42*math.cos(math.radians(a)):.0f}" cy="{y + r*.42*math.sin(math.radians(a)):.0f}" r="{r*.55:.0f}" fill="{c1}"/>' for a in (45, 135, 225, 315))
    return pet + f'<circle cx="{x}" cy="{y}" r="{r*.2:.0f}" fill="{c2}"/>' + "".join(f'<circle cx="{x + r*.3*math.cos(math.radians(a)):.0f}" cy="{y + r*.3*math.sin(math.radians(a)):.0f}" r="{r*.05:.0f}" fill="{c2}"/>' for a in range(0, 360, 30))

def lavender(x, y, h, c):
    return "".join(f'<ellipse cx="{x + (14 if i % 2 else -14)}" cy="{y + i*h/9:.0f}" rx="{22 + i*2}" ry="{34 + i*2}" fill="{c}"/>' for i in range(9))

def tulip(x, y, r, c):
    return f'<path d="M{x-r},{y-r*.6:.0f} L{x-r*.5:.0f},{y-r*.2:.0f} L{x},{y-r*.9:.0f} L{x+r*.5:.0f},{y-r*.2:.0f} L{x+r},{y-r*.6:.0f} C{x+r},{y+r*.6:.0f} {x-r},{y+r*.6:.0f} {x-r},{y-r*.6:.0f} Z" fill="{c}"/>'

def wild_bloom(c1, c2, stemc):
    """Two-ink riso look: c1 and c2 overlap with multiply; slight misregistration."""
    W, H = 3600, 4200
    r = random.Random(21)
    base_y = 3650
    stems, heads1, heads2 = [], [], []
    flowers = [("daisy", 500, 1500), ("poppy", 820, 1100), ("lav", 1080, 1650), ("tulip", 1350, 1250), ("daisy", 1620, 800),
               ("poppy", 1900, 1350), ("lav", 2120, 1000), ("daisy", 2380, 1550), ("tulip", 2620, 900), ("poppy", 2900, 1500),
               ("daisy", 3120, 1150), ("lav", 700, 2100), ("daisy", 1250, 2200), ("poppy", 2250, 2150), ("tulip", 2850, 2250)]
    for kind, x, y in flowers:
        sway = r.uniform(-160, 160)
        stems.append(f'<path d="M{x},{y} C{x+sway},{(y+base_y)/2:.0f} {x-sway*.6:.0f},{base_y-400} {x + r.uniform(-60, 60):.0f},{base_y}" fill="none" stroke="{stemc}" stroke-width="22" stroke-linecap="round"/>')
        ly = (y + base_y) / 2 + r.uniform(-200, 300); side = r.choice([-1, 1])
        stems.append(f'<path d="M{x+sway*.4:.0f},{ly:.0f} q{side*160},-40 {side*260},-220 q{-side*40},170 {-side*260},220 Z" fill="{stemc}"/>')
        if kind == "daisy": heads1.append(daisy(x, y, r.uniform(300, 380), c1, c2))
        elif kind == "poppy": heads2.append(poppy(x, y, r.uniform(270, 330), c2, stemc))
        elif kind == "lav": heads2.append(lavender(x, y - 380, 420, c2))
        else: heads1.append(tulip(x, y, r.uniform(220, 260), c1))
    grass = "".join(f'<path d="M{x},{base_y} q{r.uniform(-40,40):.0f},{-r.uniform(150,350):.0f} {r.uniform(-90,90):.0f},{-r.uniform(250,520):.0f}" fill="none" stroke="{stemc}" stroke-width="14" stroke-linecap="round"/>' for x in range(320, 3300, 55))
    body = (f'<g opacity=".95">{"".join(stems)}{grass}</g>'
            f'<g style="mix-blend-mode:multiply">{"".join(heads2)}</g>'
            f'<g transform="translate(14,-10)" style="mix-blend-mode:multiply">{"".join(heads1)}</g>'
            f'<rect x="300" y="{base_y}" width="3000" height="26" fill="{stemc}"/>')
    return svg(W, H, body)

def wild_chest(c1, c2, stemc):
    W, H = 1200, 1200
    return svg(W, H, f'<path d="M600,620 C560,820 660,960 600,1150" fill="none" stroke="{stemc}" stroke-width="16" stroke-linecap="round"/>'
               f'<path d="M610,900 q120,-30 190,-160 q-30,120 -190,160 Z" fill="{stemc}"/>' + daisy(600, 520, 420, c1, c2))

# ---------------------------------------------------------------- 6. CAP: embroidered peak icon (flat, 2 thread colours)
def cap_peak(ink, acc):
    W, H = 1600, 900
    body = (f'<path d="M140,780 L620,180 L860,480 L1010,320 L1460,780 Z" fill="none" stroke="{ink}" stroke-width="70" stroke-linejoin="round"/>'
            f'<path d="M520,305 L620,180 L760,355 L690,330 L620,390 L560,340 Z" fill="{ink}"/>'
            f'<circle cx="1180" cy="230" r="95" fill="{acc}"/>')
    return svg(W, H, body, grain=False)

# ---------------------------------------------------------------- build
if __name__ == "__main__":
    INK, BONE = "#161616", "#EFE7D6"
    save("chrome-bloom-dark", chrome_bloom("#141414")); save("chrome-bloom-light", chrome_bloom("#0c0c0c"))
    save("chest-chrome-dark", chrome_chest("#141414")); save("chest-chrome-light", chrome_chest("#0c0c0c"))
    save("sunset-peaks-dark", sunset_peaks(INK, "#F1E8D6")); save("sunset-peaks-light", sunset_peaks(BONE, "#F1E8D6"))
    save("chest-sunset-dark", sunset_chest(INK, "#F1E8D6")); save("chest-sunset-light", sunset_chest(BONE, "#F1E8D6"))
    save("gothic-rose-dark", gothic_rose(INK)); save("gothic-rose-light", gothic_rose(BONE))
    save("chest-rose-dark", rose_chest(INK)); save("chest-rose-light", rose_chest(BONE))
    save("topo-peak-dark", topo_peak(INK, "#D2552B")); save("topo-peak-light", topo_peak(BONE, "#E8733F"))
    save("chest-topo-dark", topo_chest(INK, "#D2552B")); save("chest-topo-light", topo_chest(BONE, "#E8733F"))
    save("wild-bloom-dark", wild_bloom("#F2B33D", "#E2604A", "#3E5A3A")); save("wild-bloom-light", wild_bloom("#F2B33D", "#E2604A", "#8FAF7E"))
    save("chest-wild-dark", wild_chest("#F2B33D", "#E2604A", "#3E5A3A")); save("chest-wild-light", wild_chest("#F2B33D", "#E2604A", "#8FAF7E"))
    save("cap-peak-dark", cap_peak(INK, "#D2552B")); save("cap-peak-light", cap_peak(BONE, "#E8733F"))
    print("written")
