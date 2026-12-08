"""Hero mockups for the frayed photo-strip prints: long sleeve (front print) and hoodie (back print).
Re-uses the garment shapes from mockups.py and adds fabric texture + fold shading."""
import os
from mockups import garment, img, shade, OUT

TEXTURE = ('<filter id="tx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.6" numOctaves="2" seed="4" result="n"/>'
           '<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .05 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
           '<radialGradient id="fold" cx=".5" cy=".45" r=".7"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".05"/></radialGradient>')

def hero(kind, col, view, design, x, y, w):
    g = garment(kind, col, view, creases=False)
    body_clip = {'ls': "M330,80 Q450,175 570,80 L740,130 L728,930 Q450,948 172,930 L160,130 Z"}.get(kind, "M330,80 L570,80 L740,130 L728,930 Q450,948 172,930 L160,130 Z")
    folds = (f'<path d="M300,420 Q360,520 330,700" stroke="{shade(col,.8)}" stroke-width="18" fill="none" opacity=".10" stroke-linecap="round"/>'
             f'<path d="M600,360 Q560,560 610,820" stroke="{shade(col,.8)}" stroke-width="24" fill="none" opacity=".08" stroke-linecap="round"/>')
    art = f'<image href="{img(design)}" x="{x}" y="{y}" width="{w}" style="opacity:.97"/>'
    tex = f'<path d="{body_clip}" fill="#000" filter="url(#tx)"/><path d="{body_clip}" fill="url(#fold)"/>'
    return f'<defs>{TEXTURE}</defs>{g}{folds}{art}{tex}'

def page1(view_svg, bg="#ECE8E1"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1800" viewBox="0 0 1600 1800"><rect width="100%" height="100%" fill="{bg}"/>'
            f'<svg x="140" y="150" width="1320" height="1500" viewBox="0 -60 900 1060">{view_svg}</svg></svg>')

COL = {"White": "#F3F2EE", "Black": "#1F1F20"}
JOBS = {}
for d in ("fog-mountains", "night-roses", "salt-water", "moon-tide", "open-country", "flying-somewhere", "name-in-the-snow", "grew-wild"):
    for c in ("White", "Black"):
        JOBS[f"{d}-longsleeve-{c.lower()}"] = ("ls", c, "front", f"{d}-{c.lower()}", 195, 140, 510)
        JOBS[f"{d}-hoodie-{c.lower()}"] = ("hoodie", c, "back", f"{d}-{c.lower()}", 235, 150, 430)
if __name__ == "__main__":
    for name, (k, c, v, d, x, y, w) in JOBS.items():
        open(os.path.join(OUT, name + ".svg"), "w").write(page1(hero(k, COL[c], v, d, x, y, w)))
    print(list(JOBS))
