"""Flat-lay mockup of the plum-blossom sweatsuit (zip hoodie + wide-leg sweatpants), embroidery look.
Illustrated mockup, not a photo of a made sample."""
import os
from mockups import img, shade, OUT

LS = "M330,80 Q450,175 570,80 L740,130 Q840,420 885,860 L790,880 Q745,600 722,390 L728,930 Q450,948 172,930 L178,390 Q155,600 110,880 L15,860 Q60,420 160,130 Z"
PANTS = "M224,62 L676,62 L702,250 L760,1000 L470,1004 L450,420 L430,1004 L140,1000 L198,250 Z"
BAND = "M228,0 L672,0 L676,64 L224,64 Z"

def defs(col):
    return (f'<defs><filter id="sh" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="14" stdDeviation="16" flood-opacity=".20"/></filter>'
            '<filter id="emb" x="-2%" y="-2%" width="104%" height="104%"><feDropShadow dx="1.2" dy="2" stdDeviation="1.3" flood-color="#000" flood-opacity=".45"/></filter>'
            '<filter id="hx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="1.4" numOctaves="2" seed="7" result="n"/>'
            '<feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .16 -.02"/><feComposite in2="SourceGraphic" operator="in"/></filter>'
            f'<linearGradient id="gf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{shade(col,1.05)}"/><stop offset="1" stop-color="{shade(col,.93)}"/></linearGradient>'
            f'<clipPath id="ch"><path d="{LS}"/></clipPath><clipPath id="cp"><path d="{PANTS}"/></clipPath></defs>')

def hoodie(col, sfx=''):
    dk = shade(col, .82); dd = shade(col, .7)
    return (f'<path d="M300,95 C290,-40 610,-40 600,95 Q450,190 300,95 Z" fill="{shade(col,.88)}" stroke="{dk}" stroke-width="3" filter="url(#sh)"/>'
            f'<path d="{LS}" fill="url(#gf)" stroke="{dk}" stroke-width="3" filter="url(#sh)"/>'
            f'<path d="{LS}" fill="#000" filter="url(#hx)"/>'
            f'<path d="M180,880 Q450,900 727,880 L728,930 Q450,948 172,930 Z" fill="{shade(col,.95)}" stroke="{dk}" stroke-width="2"/>'
            f'<path d="M20,818 L111,838 M790,840 L880,818" stroke="{dk}" stroke-width="2" opacity=".55"/>'
            f'<path d="M160,130 Q168,260 178,390 M740,130 Q732,260 722,390" fill="none" stroke="{dk}" stroke-width="2" opacity=".55"/>'
            f'<path d="M250,600 Q300,700 300,860 M650,600 Q600,700 600,860" fill="none" stroke="{dk}" stroke-width="3" opacity=".6"/>'
            f'<g clip-path="url(#ch)"><image href="{img("blossom-hoodie" + sfx)}" x="0" y="-60" width="900" height="1060" filter="url(#emb)"/></g>'
            f'<path d="M330,80 Q450,175 570,80" fill="none" stroke="{dk}" stroke-width="20" opacity=".45"/>'
            f'<path d="M450,128 L450,936" stroke="{dd}" stroke-width="9"/><path d="M450,128 L450,936" stroke="{shade(col,1.15)}" stroke-width="5" stroke-dasharray="2 3" opacity=".6"/>'
            f'<rect x="441" y="150" width="18" height="34" rx="5" fill="{shade(col,.6)}"/>'
            f'<path d="M405,150 Q398,240 410,300 M495,150 Q502,240 490,300" fill="none" stroke="{shade(col,.75)}" stroke-width="6" stroke-linecap="round"/>')

def pants(col, sfx=''):
    dk = shade(col, .82)
    return (f'<path d="{PANTS}" fill="url(#gf)" stroke="{dk}" stroke-width="3" filter="url(#sh)"/>'
            f'<path d="{PANTS}" fill="#000" filter="url(#hx)"/>'
            f'<path d="M300,300 Q290,650 270,990 M610,300 Q620,650 640,990" fill="none" stroke="{dk}" stroke-width="2" opacity=".25"/>'
            f'<path d="M234,92 Q262,190 300,240 M666,92 Q638,190 600,240" fill="none" stroke="{dk}" stroke-width="3" opacity=".6"/>'
            f'<g clip-path="url(#cp)"><image href="{img("blossom-pants" + sfx)}" x="140" y="0" width="620" height="1010" filter="url(#emb)"/></g>'
            f'<path d="{BAND}" fill="{shade(col,.96)}" stroke="{dk}" stroke-width="3"/>'
            f'<path d="M232,22 L668,22 M232,42 L668,42" stroke="{dk}" stroke-width="1.5" opacity=".35"/>'
            f'<path d="M436,30 Q424,90 430,150 M464,30 Q478,95 470,158" fill="none" stroke="{shade(col,.7)}" stroke-width="6" stroke-linecap="round"/>'
            f'<rect x="424" y="148" width="11" height="22" rx="3" fill="{shade(col,.5)}"/><rect x="465" y="156" width="11" height="22" rx="3" fill="{shade(col,.5)}"/>')

def page(col, bg, sfx=''):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1900" height="1300" viewBox="0 0 1900 1300"><rect width="100%" height="100%" fill="{bg}"/>'
            f'{defs(col)}'
            f'<svg x="30" y="90" width="1000" height="1178" viewBox="0 -60 900 1060">{hoodie(col, sfx)}</svg>'
            f'<svg x="1050" y="80" width="800" height="1180" viewBox="110 -20 680 1050">{pants(col, sfx)}</svg></svg>')

COLS = {"heather-grey": ("#BDBDBF", "#EDEAE4", ""), "black": ("#232325", "#E9E6E0", "-black")}
if __name__ == "__main__":
    for k, (c, bg, sfx) in COLS.items():
        open(os.path.join(OUT, f"plum-blossom-set-{k}.svg"), "w").write(page(c, bg, sfx))
    print("ok")

def detail(col, sfx, name):
    """1:1 close-up of the stitch texture (pants art, mid-bough)."""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1400" height="1400" viewBox="0 0 1400 1400">{defs(col)}'
            f'<rect width="1400" height="1400" fill="{col}"/><rect width="1400" height="1400" fill="#000" filter="url(#hx)"/>'
            f'<svg x="0" y="0" width="1400" height="1400" viewBox="1880 1650 1000 1000">'
            f'<image href="{img("blossom-pants" + sfx)}" x="0" y="0" width="3100" height="5050" filter="url(#emb)"/></svg></svg>')

if __name__ == "__main__":
    open(os.path.join(OUT, "plum-blossom-detail-heather-grey.svg"), "w").write(detail("#BDBDBF", "", "x"))
