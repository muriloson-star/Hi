"""Lamplight Club: original print designs as SVG. Rendered to transparent print PNGs by render.js.
Fonts (all SIL Open Font License, commercial use allowed): IM Fell English, Graduate, Special Elite, Cormorant Garamond, Alfa Slab One."""
import os, math
OUT = os.path.join(os.path.dirname(__file__), '..', 'designs')
FONTS = "@import url('https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=Graduate&family=Special+Elite&family=Cormorant+Garamond:ital,wght@0,500;0,700;1,500&family=Alfa+Slab+One&display=block');"

def lamp(cx, cy, s, ink):
    """Original hurricane-lamp line drawing, centred at (cx, cy), scale s (height ~ 300*s)."""
    t = lambda x, y: f"{cx + x*s:.1f},{cy + y*s:.1f}"
    w = 7*s
    return f'''<g fill="none" stroke="{ink}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round">
  <path d="M{t(-28,-150)} Q{t(0,-185)} {t(28,-150)}"/>
  <path d="M{t(-22,-150)} L{t(22,-150)} L{t(18,-128)} L{t(-18,-128)} Z"/>
  <path d="M{t(-18,-128)} C{t(-70,-100)} {t(-70,-10)} {t(-30,20)} L{t(30,20)} C{t(70,-10)} {t(70,-100)} {t(18,-128)}"/>
  <path d="M{t(0,-20)} C{t(-16,-40)} {t(-6,-70)} {t(0,-88)} C{t(6,-70)} {t(16,-40)} {t(0,-20)} Z" fill="{ink}"/>
  <path d="M{t(-40,20)} L{t(40,20)} L{t(48,40)} L{t(-48,40)} Z"/>
  <path d="M{t(-48,40)} C{t(-80,60)} {t(-80,110)} {t(-50,125)} L{t(50,125)} C{t(80,110)} {t(80,60)} {t(48,40)}"/>
  <path d="M{t(-62,125)} L{t(62,125)}"/>
  <path d="M{t(70,70)} C{t(110,70)} {t(110,110)} {t(70,112)}"/>
  <path d="M{t(-62,82)} L{t(62,82)}" stroke-dasharray="{3*s:.1f} {9*s:.1f}"/>
</g>'''

def bird(cx, cy, s, ink):
    """Original perched-songbird line drawing."""
    t = lambda x, y: f"{cx + x*s:.1f},{cy + y*s:.1f}"
    w = 7*s
    return f'''<g fill="none" stroke="{ink}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round">
  <path d="M{t(-70,-40)} C{t(-60,-95)} {t(5,-100)} {t(20,-55)} C{t(70,-45)} {t(110,10)} {t(150,55)} L{t(100,48)} C{t(60,70)} {t(-10,75)} {t(-45,30)} C{t(-62,10)} {t(-72,-15)} {t(-70,-40)} Z"/>
  <path d="M{t(-70,-48)} L{t(-102,-40)} L{t(-70,-32)}"/>
  <circle cx="{cx-38*s:.1f}" cy="{cy-55*s:.1f}" r="{6*s:.1f}" fill="{ink}" stroke="none"/>
  <path d="M{t(-10,-10)} C{t(30,-20)} {t(80,10)} {t(110,45)}"/>
  <path d="M{t(5,8)} C{t(40,5)} {t(70,25)} {t(92,44)}"/>
  <path d="M{t(-5,72)} L{t(-12,112)} M{t(25,72)} L{t(22,112)}"/>
  <path d="M{t(-120,115)} C{t(-40,105)} {t(60,108)} {t(170,122)}"/>
  <path d="M{t(110,113)} C{t(125,95)} {t(140,92)} {t(155,96)}"/>
</g>'''

def books(cx, cy, s, ink):
    t = lambda x, y: f"{cx + x*s:.1f},{cy + y*s:.1f}"
    w = 7*s
    return f'''<g fill="none" stroke="{ink}" stroke-width="{w:.1f}" stroke-linejoin="round" stroke-linecap="round">
  <rect x="{cx-120*s:.1f}" y="{cy+20*s:.1f}" width="{240*s:.1f}" height="{40*s:.1f}" rx="{4*s:.1f}"/>
  <path d="M{t(-100,20)} L{t(-100,60)} M{t(80,20)} L{t(80,60)}"/>
  <rect x="{cx-100*s:.1f}" y="{cy-25*s:.1f}" width="{210*s:.1f}" height="{45*s:.1f}" rx="{4*s:.1f}"/>
  <path d="M{t(-60,-25)} L{t(-60,20)} M{t(-48,-25)} L{t(-48,20)}"/>
  <path d="M{t(-110,-25)} L{t(-95,-80)} L{t(105,-80)} L{t(90,-25)}"/>
  <path d="M{t(-20,-80)} C{t(-10,-60)} {t(-10,-45)} {t(-18,-25)}"/>
</g>'''

def arc_text(text, cx, cy, r, size, font, ink, top=True, spacing=6, weight=400):
    pid = f"a{abs(hash((text, cx, cy, r, top)))%10**8}"
    if top:
        d = f"M{cx-r},{cy} A{r},{r} 0 0 1 {cx+r},{cy}"
    else:
        d = f"M{cx-r},{cy} A{r},{r} 0 0 0 {cx+r},{cy}"
    return f'''<path id="{pid}" d="{d}" fill="none"/>
<text font-family="{font}" font-size="{size}" fill="{ink}" letter-spacing="{spacing}" font-weight="{weight}" text-anchor="middle" dominant-baseline="{'auto' if top else 'hanging'}"><textPath href="#{pid}" startOffset="50%">{text}</textPath></text>'''

def svg(w, h, body):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{FONTS}</style>{body}</svg>'

def crest(ink, accent):
    W, H = 3600, 3600
    c = W/2
    b = f'''<circle cx="{c}" cy="{c}" r="1640" fill="none" stroke="{ink}" stroke-width="36"/>
<circle cx="{c}" cy="{c}" r="1560" fill="none" stroke="{ink}" stroke-width="12"/>
{arc_text("LAMPLIGHT CLUB", c, c, 1340, 300, "Graduate", ink, True, 40)}
{arc_text("FOR THE OFFLINE HOURS", c, c, 1300, 170, "IM Fell English", ink, False, 30)}
{lamp(c, c+90, 4.6, ink)}
<text x="{c-1080}" y="{c+70}" font-family="IM Fell English" font-size="210" fill="{accent}" text-anchor="middle">EST.</text>
<text x="{c+1080}" y="{c+70}" font-family="IM Fell English" font-size="210" fill="{accent}" text-anchor="middle">2027</text>
'''
    return svg(W, H, b)

def library_card(ink, accent):
    W, H = 3600, 4800
    rows = [("1/12", "THE WINTER EVENINGS"), ("2/02", "SNOW, A CHAIR, A NOVEL"), ("3/19", "ONE MORE CHAPTER"), ("5/30", "THE LONG WAY HOME"), ("8/14", "A PORCH, A PAPERBACK"), ("10/31", "LAMP ON, PHONE OFF")]
    y0 = 1450; lh = 360
    lines = "".join(f'<line x1="300" y1="{y0+i*lh}" x2="3300" y2="{y0+i*lh}" stroke="{ink}" stroke-width="10"/>' for i in range(len(rows)+1))
    txt = "".join(f'<text x="420" y="{y0+i*lh+270}" font-family="Special Elite" font-size="150" fill="{ink}">{d}</text><text x="1050" y="{y0+i*lh+270}" font-family="Special Elite" font-size="150" fill="{ink}">{t}</text>' for i,(d,t) in enumerate(rows))
    b = f'''<rect x="300" y="300" width="3000" height="4200" fill="none" stroke="{ink}" stroke-width="30"/>
<text x="1800" y="640" font-family="Graduate" font-size="250" fill="{ink}" text-anchor="middle" letter-spacing="30">LAMPLIGHT CLUB</text>
<text x="1800" y="900" font-family="IM Fell English" font-style="italic" font-size="200" fill="{ink}" text-anchor="middle">Lending Library</text>
<text x="420" y="1330" font-family="Special Elite" font-size="120" fill="{ink}">DATE DUE</text><text x="1050" y="1330" font-family="Special Elite" font-size="120" fill="{ink}">BORROWED FOR</text>
<line x1="930" y1="1450" x2="930" y2="{y0+len(rows)*lh}" stroke="{ink}" stroke-width="10"/>
{lines}{txt}
<g transform="rotate(-9 2400 4100)"><rect x="1550" y="3800" width="1700" height="620" rx="40" fill="none" stroke="{accent}" stroke-width="34"/><rect x="1600" y="3850" width="1600" height="520" rx="24" fill="none" stroke="{accent}" stroke-width="12"/>
<text x="2400" y="4100" font-family="Alfa Slab One" font-size="220" fill="{accent}" text-anchor="middle" letter-spacing="10">RETURNED LATE</text>
<text x="2400" y="4290" font-family="Special Elite" font-size="140" fill="{accent}" text-anchor="middle" letter-spacing="14">ON PURPOSE</text></g>'''
    return svg(W, H, b)

def one_more_chapter(ink, accent):
    W, H = 3600, 3000
    c = W/2
    b = f'''{arc_text("ONE MORE", c, 820+2600, 2600, 460, "Alfa Slab One", ink, True, 20)}
<text x="{c}" y="1840" font-family="Alfa Slab One" font-size="560" fill="{ink}" text-anchor="middle" letter-spacing="20">CHAPTER</text>
{books(c, 2330, 3.4, accent)}
<text x="{c}" y="2860" font-family="IM Fell English" font-style="italic" font-size="190" fill="{ink}" text-anchor="middle">Lamplight Club · Reading Dept.</text>'''
    return svg(W, H, b)

def early_bird(ink, accent):
    W, H = 3600, 3600
    c = W/2
    b = f'''<rect x="250" y="250" width="3100" height="3100" rx="60" fill="none" stroke="{ink}" stroke-width="30"/>
<text x="{c}" y="760" font-family="Graduate" font-size="300" fill="{ink}" text-anchor="middle" letter-spacing="40">EARLY BIRD</text>
<text x="{c}" y="1040" font-family="Graduate" font-size="300" fill="{ink}" text-anchor="middle" letter-spacing="40">CLUB</text>
{bird(c-60, 1900, 7.2, ink)}
<line x1="700" y1="2800" x2="2900" y2="2800" stroke="{ink}" stroke-width="12"/>
<text x="{c}" y="3060" font-family="IM Fell English" font-style="italic" font-size="200" fill="{accent}" text-anchor="middle">Lamplight Club · Field Dept.</text>'''
    return svg(W, H, b)

def wordmark(ink):
    W, H = 3600, 1200
    b = f'''<text x="1800" y="640" font-family="Cormorant Garamond" font-weight="700" font-size="560" fill="{ink}" text-anchor="middle" letter-spacing="60">LAMPLIGHT</text>
<text x="1800" y="1000" font-family="Graduate" font-size="200" fill="{ink}" text-anchor="middle" letter-spacing="120">CLUB · EST. 2027</text>'''
    return svg(W, H, b)

def chest(ink):
    """Small left-chest / embroidery mark: lamp + LC."""
    W, H = 1200, 1200
    b = f'''{lamp(600, 520, 2.0, ink)}
<text x="600" y="1080" font-family="Graduate" font-size="150" fill="{ink}" text-anchor="middle" letter-spacing="30">LAMPLIGHT</text>'''
    return svg(W, H, b)

def walking(ink, accent):
    W, H = 3600, 3600
    c = W/2
    pts = [(700,2500),(1000,2300),(1250,2420),(1500,2150),(1800,2250),(2050,1980),(2350,2080),(2650,1850),(2900,1900)]
    d = "M" + " ".join(f"{x},{y}" for x,y in pts)
    b = f'''{arc_text("LONG WALK", c, 1100+2600, 2600, 420, "Alfa Slab One", ink, True, 24)}
<text x="{c}" y="1650" font-family="Alfa Slab One" font-size="420" fill="{ink}" text-anchor="middle" letter-spacing="24">SOCIETY</text>
<path d="{d}" fill="none" stroke="{accent}" stroke-width="26" stroke-dasharray="10 70" stroke-linecap="round"/>
<circle cx="700" cy="2500" r="55" fill="{accent}"/><circle cx="2900" cy="1900" r="55" fill="none" stroke="{accent}" stroke-width="22"/>
<text x="{c}" y="2900" font-family="Special Elite" font-size="170" fill="{ink}" text-anchor="middle" letter-spacing="10">NO PODCAST · NO PACE · NO HURRY</text>
<text x="{c}" y="3200" font-family="IM Fell English" font-style="italic" font-size="190" fill="{ink}" text-anchor="middle">Lamplight Club · Walking Dept.</text>'''
    return svg(W, H, b)

# Colourways: ink on light garments, and cream on dark garments
DARK = ("#22352B", "#7A2E2A")    # forest green + oxblood, for cream/ecru garments
LIGHT = ("#EFE6D2", "#D9A441")   # cream + mustard, for navy/green/black garments
designs = {
  "crest": crest, "library-card": library_card, "one-more-chapter": one_more_chapter,
  "early-bird": early_bird, "walking": walking,
}
if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in designs.items():
        open(f"{OUT}/{name}-ink.svg", "w").write(fn(*DARK))
        open(f"{OUT}/{name}-cream.svg", "w").write(fn(*LIGHT))
    for tag, ink in (("ink", DARK[0]), ("cream", LIGHT[0])):
        open(f"{OUT}/wordmark-{tag}.svg", "w").write(wordmark(ink))
        open(f"{OUT}/chest-{tag}.svg", "w").write(chest(ink))
    print(sorted(os.listdir(OUT)))
