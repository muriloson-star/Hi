"""Flat-lay mockups (front + back) drawn in SVG with the real print files placed at print size. Rendered by render.js-style Playwright (see mockups.js)."""
import base64, os, json
D = os.path.join(os.path.dirname(__file__), '..', 'designs', 'png')
OUT = os.path.join(os.path.dirname(__file__), '..', 'mockups', 'html'); os.makedirs(OUT, exist_ok=True)
def img(name): return 'data:image/png;base64,' + base64.b64encode(open(os.path.join(D, name + '.png'), 'rb').read()).decode()
def shade(c, f):
    c = c.lstrip('#'); r, g, b = (int(c[i:i+2], 16) for i in (0, 2, 4))
    return '#%02x%02x%02x' % tuple(max(0, min(255, int(v * f))) for v in (r, g, b))

BOXY = "M305,90 Q450,{n} 595,90 L790,140 L895,430 L765,462 L738,365 L742,905 Q450,920 158,905 L162,365 L135,462 L5,430 L110,140 Z"
TEE = "M330,80 Q450,{n} 570,80 L740,130 L880,330 L770,405 L730,335 L735,950 Q450,968 165,950 L170,335 L130,405 L20,330 L160,130 Z"
LS = "M330,80 Q450,{n} 570,80 L740,130 Q840,420 885,860 L790,880 Q745,600 722,390 L728,930 Q450,948 172,930 L178,390 Q155,600 110,880 L15,860 Q60,420 160,130 Z"
HOOD = "M300,95 C300,-60 600,-60 600,95 Q450,150 300,95 Z"
def garment(kind, col, view, creases=True):
    n = 175 if view == 'front' else 108
    d = {'tee': TEE, 'boxy': BOXY}.get(kind, LS).format(n=n)
    dark = shade(col, .86); light = shade(col, 1.06)
    parts = [f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{light}"/><stop offset="1" stop-color="{shade(col,.95)}"/></linearGradient>'
             f'<filter id="s" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-opacity=".18"/></filter></defs>']
    if kind == 'hoodie' and view == 'back':
        parts.append(f'<path d="M290,110 C270,-40 630,-40 610,110 Z" fill="url(#g)" stroke="{dark}" stroke-width="3" filter="url(#s)"/>')
    parts.append(f'<path d="{d}" fill="url(#g)" stroke="{dark}" stroke-width="3" filter="url(#s)"/>')
    if kind == 'boxy':
        parts.append(f'<path d="M305,90 Q450,{n} 595,90" fill="none" stroke="{dark}" stroke-width="22" opacity=".55"/>')
    elif kind == 'tee':
        parts.append(f'<path d="M330,80 Q450,{n} 570,80" fill="none" stroke="{dark}" stroke-width="16" opacity=".55"/>')
    else:
        parts.append(f'<path d="M330,80 Q450,{n} 570,80" fill="none" stroke="{dark}" stroke-width="26" opacity=".5"/>')
        parts.append(f'<path d="M180,895 Q450,915 726,895" fill="none" stroke="{dark}" stroke-width="3" opacity=".6"/>')
        parts.append(f'<path d="M95,830 L800,830" fill="none" stroke="none"/><path d="M100,835 L795,850" stroke="none"/>')
    if kind == 'hoodie' and view == 'front':
        parts.append(f'<path d="M300,95 C290,-40 610,-40 600,95 Q450,190 300,95 Z" fill="{shade(col,.9)}" stroke="{dark}" stroke-width="3"/>')
        parts.append(f'<path d="M435,170 L430,330 M465,170 L470,330" stroke="{shade(col,.75)}" stroke-width="7" stroke-linecap="round"/>')
        parts.append(f'<path d="M290,700 L340,600 L560,600 L610,700 L610,860 L290,860 Z" fill="none" stroke="{dark}" stroke-width="3" opacity=".7"/>')
    if creases:
        parts.append(f'<path d="M260,300 Q300,520 250,760 M640,300 Q600,520 650,760" fill="none" stroke="{dark}" stroke-width="2" opacity=".18"/>')
    return "".join(parts)

def placed(design, x, y, w, blend):
    return f'<image href="{img(design)}" x="{x}" y="{y}" width="{w}" style="mix-blend-mode:{blend};opacity:.94"/>'

def cap(col, design):
    dark = shade(col, .82)
    return (f'<defs><filter id="s"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-opacity=".18"/></filter></defs>'
            f'<path d="M170,640 C170,170 730,170 730,640 Z" fill="{col}" stroke="{dark}" stroke-width="3" filter="url(#s)"/>'
            f'<path d="M450,290 L450,640 M330,315 Q340,470 315,640 M570,315 Q560,470 585,640" fill="none" stroke="{dark}" stroke-width="2" opacity=".35"/>'
            f'<circle cx="450" cy="288" r="13" fill="{dark}"/>'
            f'<path d="M150,640 Q450,600 750,640 Q760,700 700,745 Q450,830 200,745 Q140,700 150,640 Z" fill="{shade(col,.9)}" stroke="{dark}" stroke-width="3" filter="url(#s)"/>'
            f'<path d="M185,668 Q450,640 715,668" fill="none" stroke="{dark}" stroke-width="3" stroke-dasharray="10 10" opacity=".45"/>'
            + placed(design, 315, 400, 270, 'normal'))

def page(views, bg="#F1ECE2"):
    W = 900 * len(views) + 200
    body = "".join(f'<svg x="{100 + i*900}" y="140" width="900" height="1000" viewBox="0 -60 900 1060">{v}</svg>' for i, v in enumerate(views))
    lab = "".join(f'<text x="{100 + i*900 + 450}" y="1240" font-family="Inter" font-size="30" letter-spacing="6" fill="#8a8478" text-anchor="middle">{l}</text>' for i, l in enumerate(["FRONT", "BACK"][:len(views)])) if len(views) > 1 else ''
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="1300" viewBox="0 0 {W} 1300"><rect width="100%" height="100%" fill="{bg}"/>{body}{lab}</svg>'

# Garment colours (approximations of blank colours; confirm against the POD swatches)
C = {"Bone": "#E7DFCF", "Washed Black": "#2B2B2C", "Ash": "#C8C6C1", "Black": "#1E1E1F", "Stone": "#CFC6B4"}
LIGHTS = {"Bone", "Ash", "Stone"}
def ink(col): return 'dark' if col in LIGHTS else 'light'
def blend(col): return 'multiply' if col in LIGHTS else 'normal'
PRODUCTS = {
 "chrome-bloom-tee": ("boxy", ["Washed Black", "Bone"], "chest-chrome", "chrome-bloom", (245, 200, 410)),
 "sunset-peaks-tee": ("boxy", ["Bone", "Washed Black"], "chest-sunset", "sunset-peaks", (255, 190, 390)),
 "wild-bloom-tee": ("boxy", ["Bone", "Washed Black"], "chest-wild", "wild-bloom", (250, 195, 400)),
 "gothic-rose-hoodie": ("hoodie", ["Washed Black", "Bone"], "chest-rose", "gothic-rose", (255, 180, 390)),
 "topo-peak-hoodie": ("hoodie", ["Bone", "Washed Black"], "chest-topo", "topo-peak", (250, 190, 400)),
}
if __name__ == "__main__":
    jobs = []
    for slug, (kind, cols, front, back, (bx, by, bw)) in PRODUCTS.items():
        for col in cols:
            k = 'tee' if kind == 'tee' else kind
            f = garment(k, C[col], 'front') + placed(f"{front}-{ink(col)}", 515, 215 if kind != 'hoodie' else 345, 110, blend(col))
            b = garment(k, C[col], 'back') + placed(f"{back}-{ink(col)}", bx, by, bw, blend(col))
            name = f"{slug}-{col.lower().replace(' ', '-')}"
            open(f"{OUT}/{name}.svg", "w").write(page([f, b])); jobs.append(name)
    for col in ["Black", "Stone"]:
        name = f"peak-cap-{col.lower()}"
        open(f"{OUT}/{name}.svg", "w").write(page([cap(C[col], f"cap-peak-{ink(col)}")])); jobs.append(name)
    print(len(jobs), jobs)
