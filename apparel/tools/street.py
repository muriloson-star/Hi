"""Lamplight Club v2: streetwear back prints. Original artwork; all fonts SIL OFL (commercial use OK):
UnifrakturMaguntia, Pirata One, Anton, Archivo Black, Space Mono, Silkscreen."""
import os, random
OUT = os.path.join(os.path.dirname(__file__), '..', 'designs'); os.makedirs(OUT, exist_ok=True)
FONTS = "@import url('https://fonts.googleapis.com/css2?family=UnifrakturMaguntia&family=Pirata+One&family=Anton&family=Archivo+Black&family=Space+Mono:wght@400;700&family=Silkscreen:wght@400;700&display=block');"
DISTRESS = '''<filter id="d" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.06" numOctaves="4" seed="7" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  -14 0 0 0 9.2" result="m"/><feComposite in="SourceGraphic" in2="m" operator="in"/></filter>'''
def svg(w, h, body, distress=True):
    g = f'<g filter="url(#d)">{body}</g>' if distress else body
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs><style>{FONTS}</style>{DISTRESS}</defs>{g}</svg>'
def T(x, y, s, txt, font, fill, anchor="middle", ls=0, extra=""):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{s}" fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}" {extra}>{txt}</text>'
def barcode(x, y, w, h, ink, seed=1):
    r = random.Random(seed); out = []; cx = x
    while cx < x + w:
        bw = r.choice([6, 6, 10, 14, 20]); out.append(f'<rect x="{cx}" y="{y}" width="{bw}" height="{h}" fill="{ink}"/>'); cx += bw + r.choice([6, 10, 14])
    return "".join(out)

# A. OFFLINE: blackletter back print
def offline(ink, acc):
    W, H = 3600, 4200
    b = (T(1800, 520, 118, "LAMPLIGHT CLUB · OFF-GRID DIVISION", "Space Mono", ink, ls=10, extra='font-weight="700"')
       + f'<line x1="300" y1="640" x2="3300" y2="640" stroke="{ink}" stroke-width="14"/>'
       + T(1800, 1950, 1250, "Offline", "UnifrakturMaguntia", ink)
       + T(1800, 2600, 230, "NO SIGNAL SINCE 2027", "Anton", acc, ls=40)
       + f'<line x1="300" y1="2820" x2="3300" y2="2820" stroke="{ink}" stroke-width="14"/>'
       + T(300, 3040, 110, "PHONE: DRAWER", "Space Mono", ink, "start") + T(300, 3190, 110, "LAMP: ON", "Space Mono", ink, "start") + T(300, 3340, 110, "STATUS: UNREACHABLE", "Space Mono", ink, "start")
       + barcode(2150, 2960, 1150, 300, ink, 3) + T(2725, 3390, 90, "LC—001 / 2027", "Space Mono", ink)
       + T(1800, 3900, 120, "FOR THE OFFLINE HOURS", "Silkscreen", acc, ls=30))
    return svg(W, H, b)

# B. AIRPLANE MODE: brutalist stack
def airplane(ink, acc):
    W, H = 3600, 4600
    bars = "".join(f'<rect x="{2760+i*130}" y="{3560-i*170}" width="90" height="{140+i*170}" fill="{ink}"/>' for i in range(4))
    b = (T(300, 1250, 1050, "AIRPLANE", "Anton", ink, "start", 10, 'textLength="3000" lengthAdjust="spacingAndGlyphs"')
       + T(300, 2350, 1050, "MODE", "Anton", ink, "start", 10, 'textLength="2150" lengthAdjust="spacingAndGlyphs"')
       + f'<rect x="2540" y="1420" width="760" height="930" fill="{acc}"/>'
       + T(2920, 2080, 430, "ON", "Archivo Black", ink)
       + f'<g>{bars}<line x1="2700" y1="3720" x2="3300" y2="3060" stroke="{acc}" stroke-width="60" stroke-linecap="round"/></g>'
       + f'<line x1="300" y1="2600" x2="3300" y2="2600" stroke="{ink}" stroke-width="16"/>'
       + "".join(T(300, 2830 + i*170, 115, t, "Space Mono", ink, "start") for i, t in enumerate(["01 NOTIFICATIONS ..... MUTED", "02 GROUP CHAT ........ LATER", "03 SCREEN TIME ....... 0H 0M", "04 LOCATION .......... PAGE 212", "05 BACK ONLINE ....... TOMORROW"]))
       + f'<line x1="300" y1="3800" x2="3300" y2="3800" stroke="{ink}" stroke-width="16"/>'
       + T(300, 4100, 170, "LAMPLIGHT CLUB", "Archivo Black", ink, "start", 10) + T(3300, 4100, 120, "REF. LC-002", "Space Mono", ink, "end"))
    return svg(W, H, b)

# C. CAUTION: CURRENTLY READING: hazard warning label
def caution(ink, acc):
    W, H = 3600, 4400
    stripes = "".join(f'<polygon points="{x},300 {x+160},300 {x+20},440 {x-140},440" fill="{ink}"/>' for x in range(300, 3460, 320))
    stripes2 = "".join(f'<polygon points="{x},3960 {x+160},3960 {x+20},4100 {x-140},4100" fill="{ink}"/>' for x in range(300, 3460, 320))
    tri = f'<polygon points="1800,700 2600,2050 1000,2050" fill="none" stroke="{ink}" stroke-width="80" stroke-linejoin="round"/>'
    book = (f'<path d="M1500,1520 Q1650,1440 1800,1530 Q1950,1440 2100,1520 L2100,1860 Q1950,1790 1800,1870 Q1650,1790 1500,1860 Z" fill="{ink}"/>'
            f'<line x1="1800" y1="1530" x2="1800" y2="1870" stroke="{acc}" stroke-width="22"/>')
    b = (f'<clipPath id="fr"><rect x="300" y="300" width="3000" height="3800"/></clipPath><rect x="300" y="300" width="3000" height="3800" fill="none" stroke="{ink}" stroke-width="40"/><g clip-path="url(#fr)">' + stripes + stripes2 + '</g>'
       + tri + book
       + T(1800, 2560, 470, "CAUTION", "Archivo Black", acc, ls=30)
       + T(1800, 3000, 300, "CURRENTLY READING", "Anton", ink, ls=24)
       + T(1800, 3260, 150, "DO NOT DISTURB · DO NOT SPOIL", "Space Mono", ink, extra='font-weight="700"')
       + T(1800, 3560, 80, "OCCUPANT MAY BE IN ANOTHER CENTURY. APPROACH WITH SNACKS.", "Space Mono", ink)
       + T(1800, 3720, 95, "LAMPLIGHT CLUB · READING DEPT. · REF. LC-003", "Space Mono", ink))
    return svg(W, H, b)

# D. NIGHT OWL SOCIETY: original owl, blackletter arch
def owl_art(cx, cy, s, ink, acc):
    t = lambda x, y: f"{cx+x*s:.0f},{cy+y*s:.0f}"; w = 16*s
    return f'''<g fill="none" stroke="{ink}" stroke-width="{w:.0f}" stroke-linejoin="round" stroke-linecap="round">
<path d="M{t(-150,-120)} L{t(-120,-230)} L{t(-60,-150)} Q{t(0,-175)} {t(60,-150)} L{t(120,-230)} L{t(150,-120)} C{t(200,0)} {t(190,200)} {t(0,260)} C{t(-190,200)} {t(-200,0)} {t(-150,-120)} Z" fill="{ink}"/>
<circle cx="{cx-62*s:.0f}" cy="{cy-70*s:.0f}" r="{62*s:.0f}" fill="{acc}" stroke="none"/><circle cx="{cx+62*s:.0f}" cy="{cy-70*s:.0f}" r="{62*s:.0f}" fill="{acc}" stroke="none"/>
<circle cx="{cx-62*s:.0f}" cy="{cy-70*s:.0f}" r="{26*s:.0f}" fill="{ink}" stroke="none"/><circle cx="{cx+62*s:.0f}" cy="{cy-70*s:.0f}" r="{26*s:.0f}" fill="{ink}" stroke="none"/>
<path d="M{t(-18,-10)} L{t(0,30)} L{t(18,-10)} Z" fill="{acc}" stroke="none"/>
<path d="M{t(-70,80)} Q{t(0,110)} {t(70,80)} M{t(-55,130)} Q{t(0,160)} {t(55,130)} M{t(-35,180)} Q{t(0,205)} {t(35,180)}" stroke="{acc}" stroke-width="{10*s:.0f}"/>
<path d="M{t(-280,270)} L{t(280,270)}" stroke-width="{22*s:.0f}"/><path d="M{t(-60,262)} L{t(-60,290)} M{t(60,262)} L{t(60,290)}" stroke-width="{18*s:.0f}"/></g>'''
def nightowl(ink, acc):
    W, H = 3600, 4400
    b = (f'<path id="arc" d="M300,1350 Q1800,150 3300,1350" fill="none"/>'
       + f'<text font-family="Pirata One" font-size="560" fill="{ink}" text-anchor="middle" letter-spacing="10"><textPath href="#arc" startOffset="50%">Night Owl Society</textPath></text>'
       + owl_art(1800, 2300, 4.0, ink, acc)
       + T(1800, 3830, 210, "MEMBERS READ AFTER MIDNIGHT", "Anton", ink, ls=30)
       + T(1800, 4110, 120, "LAMPLIGHT CLUB · EST. 2027 · CHAPTER 00:00", "Space Mono", acc, extra='font-weight="700"'))
    return svg(W, H, b)

# E. LAMPLIGHT RACING: slow-since-2027 moto parody with fictional sponsor patches
def racing(ink, acc):
    W, H = 3600, 4400
    chk = "".join(f'<rect x="{300+ (i%16)*187.5:.1f}" y="{300+(i//16)*187.5:.1f}" width="187.5" height="187.5" fill="{ink}"/>' for i in range(32) if (i%16 + i//16) % 2 == 0)
    patch = lambda x, y, w, h, top, bot: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="40" fill="none" stroke="{ink}" stroke-width="22"/>'
        + T(x+w/2, y+h*0.52, h*0.34, top, "Archivo Black", ink, extra='font-style="italic"') + T(x+w/2, y+h*0.82, h*0.15, bot, "Space Mono", ink, extra='font-weight="700"'))
    b = (chk
       + T(1800, 1350, 640, "LAMPLIGHT", "Archivo Black", ink, extra='font-style="italic" textLength="3000" lengthAdjust="spacingAndGlyphs"')
       + f'<rect x="300" y="1480" width="3000" height="420" fill="{acc}"/>' + T(1800, 1810, 330, "RACING DEPT.", "Anton", ink, ls=60)
       + T(1800, 2200, 200, "SLOW SINCE 2027", "Space Mono", ink, extra='font-weight="700"', ls=20)
       + patch(300, 2450, 1440, 560, "PAPERBACK", "MOTOR OIL · EST. 1935")
       + patch(1860, 2450, 1440, 560, "DOG-EAR", "ALL-SEASON TIRES")
       + patch(300, 3120, 1440, 560, "MARGINALIA", "PIT CREW NOTES")
       + patch(1860, 3120, 1440, 560, "CHAPTER 9", "NO. 1 IN THE SLOW LANE")
       + T(1800, 4050, 110, "NO PACE · NO PODIUM · NO HURRY · LAP 001", "Space Mono", ink))
    return svg(W, H, b)

def chest_lc(ink):
    W, H = 1200, 1200
    return svg(W, H, T(600, 780, 700, "LC", "UnifrakturMaguntia", ink) + T(600, 1040, 110, "OFFLINE", "Space Mono", ink, ls=40, extra='font-weight="700"'), distress=False)
def cap_mark(ink):
    W, H = 1800, 700
    return svg(W, H, T(900, 520, 520, "Offline", "UnifrakturMaguntia", ink), distress=False)

ON_LIGHT = ("#141414", "#E4572E")   # near-black + safety orange, for bone/ivory/grey garments
ON_DARK = ("#EDE6D6", "#E4572E")    # bone + safety orange, for black/washed garments
D = {"offline": offline, "airplane-mode": airplane, "caution-reading": caution, "night-owl": nightowl, "racing-dept": racing}
if __name__ == "__main__":
    for n, f in D.items():
        open(f"{OUT}/{n}-dark.svg", "w").write(f(*ON_LIGHT)); open(f"{OUT}/{n}-light.svg", "w").write(f(*ON_DARK))
    for tag, ink in (("dark", ON_LIGHT[0]), ("light", ON_DARK[0])):
        open(f"{OUT}/chest-lc-{tag}.svg", "w").write(chest_lc(ink)); open(f"{OUT}/cap-offline-{tag}.svg", "w").write(cap_mark(ink))
    print(sorted(x for x in os.listdir(OUT) if x.endswith('.svg')))

def logo(ink):
    W, H = 3400, 560
    return svg(W, H, T(1700, 420, 400, "Lamplight Club", "UnifrakturMaguntia", ink), distress=False)
if __name__ == "__main__":
    open(f"{OUT}/logo-lamplight-ink.svg", "w").write(logo("#141414")); open(f"{OUT}/logo-lamplight-bone.svg", "w").write(logo("#EDE6D6"))
