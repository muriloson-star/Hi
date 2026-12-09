"""Technical flats (line drawings) for the quote-series garments, with points of measure (POM)
and the print-placement box drawn to scale. Units: inches, size M of the selected spec.

Outputs SVG into production/quote-series/techpack/flats/; render to PNG with
    node tools/render_svgs.js production/quote-series/techpack/flats
"""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'production', 'quote-series', 'techpack', 'flats')
S = 22  # px per inch on the drawing
INK = '#161615'
ACC = '#C2410C'   # POM / dimension colour
PRINT = '#2563EB'  # print box colour
FONT = "font-family='Helvetica, Arial, sans-serif'"

# Size-M garment geometry (inches). Replaced by the chosen blank's official chart in the spec sheet;
# the flats only need correct proportions + the print box at true scale.
LS = dict(chest_half=23.0, length_hps=28.5, shoulder=21.5, sleeve=25.0, armhole=10.5, cuff=2.75,
          hem_rib=0, neck_w=7.5, neck_drop_f=3.25, neck_drop_b=1.0, rib=1.0, cuff_w=4.25)
HD = dict(chest_half=24.0, length_hps=28.0, shoulder=22.5, sleeve=24.0, armhole=11.0, cuff=3.0,
          hem_rib=3.0, neck_w=8.0, neck_drop_f=3.5, neck_drop_b=1.0, rib=0, cuff_w=4.5,
          pocket_w=13.0, pocket_h=7.5, hood_h=14.0)
PRINT_BOX = dict(w=10.15, h=14.7)  # largest quote-series artwork (fog mountains), measured


def txt(x, y, s, size=13, col=INK, anchor='middle', weight='normal'):
    return f"<text x='{x:.1f}' y='{y:.1f}' {FONT} font-size='{size}' fill='{col}' text-anchor='{anchor}' font-weight='{weight}'>{s}</text>"


def dim(x1, y1, x2, y2, label, off=0, side='h'):
    """Dimension line with end ticks and a POM label."""
    out = [f"<line x1='{x1:.1f}' y1='{y1:.1f}' x2='{x2:.1f}' y2='{y2:.1f}' stroke='{ACC}' stroke-width='1.2' marker-start='url(#a)' marker-end='url(#a)'/>"]
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    if side == 'h':
        out.append(f"<rect x='{mx-13:.1f}' y='{my-11:.1f}' width='26' height='18' rx='9' fill='{ACC}'/>" + txt(mx, my + 3, label, 11, 'white', weight='bold'))
    else:
        out.append(f"<rect x='{mx-13:.1f}' y='{my-9:.1f}' width='26' height='18' rx='9' fill='{ACC}'/>" + txt(mx, my + 4, label, 11, 'white', weight='bold'))
    return '\n'.join(out)


def body(g, cx, top, view, kind):
    """Return SVG for a drop-shoulder top (tee or hoodie) front/back."""
    ch, L, sh = g['chest_half'] * S, g['length_hps'] * S, g['shoulder'] * S
    nw = g['neck_w'] * S
    nd = (g['neck_drop_f'] if view == 'front' else g['neck_drop_b']) * S
    slope = 1.0 * S
    sl, ah, cuff = g['sleeve'] * S, g['armhole'] * S, g['cuff_w'] * S
    xL, xR = cx - ch / 2 - 0.0, cx + ch / 2
    shL, shR = cx - sh / 2, cx + sh / 2
    hps_y = top
    sh_y = top + slope
    arm_y = sh_y + ah
    hem_y = top + L
    # sleeve: drop shoulder, angled down ~ 52 degrees from shoulder point
    import math
    ang = math.radians(34)
    def sleeve(sign):
        sx, sy = (shL if sign < 0 else shR), sh_y
        ax, ay = (xL if sign < 0 else xR), arm_y
        ux, uy = sign * math.sin(ang), math.cos(ang)  # direction down-out
        ex, ey = sx + ux * sl, sy + uy * sl          # cuff end along top line
        # cuff perpendicular
        px, py = -uy * sign, ux * sign
        cw = cuff
        e2x, e2y = ex + px * cw * sign * -1 * -1, ey + py * cw * -1 * -1
        e2x, e2y = ex - sign * uy * cw * -1 * 0 + (-ux * 0) , ey
        # simpler: cuff end points
        c1 = (ex, ey)
        c2 = (ex - sign * math.cos(ang) * cw, ey + math.sin(ang) * cw)
        return (sx, sy), c1, c2, (ax, ay)
    lS, lC1, lC2, lA = sleeve(-1)
    rS, rC1, rC2, rA = sleeve(1)
    p = []
    # outline
    pts = [(cx - nw / 2, hps_y), lS, lC1, lC2, lA, (xL, hem_y), (xR, hem_y), rA, rC2, rC1, rS, (cx + nw / 2, hps_y)]
    d = 'M ' + ' L '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
    # neckline curve
    d += f' Q {cx:.1f},{hps_y + nd * 1.9:.1f} {cx - nw / 2:.1f},{hps_y:.1f} Z'
    p.append(f"<path d='{d}' fill='white' stroke='{INK}' stroke-width='2' stroke-linejoin='round'/>")
    # neck rib
    rib = 0.9 * S
    if kind == 'tee':
        p.append(f"<path d='M {cx - nw/2 + 0:.1f},{hps_y:.1f} Q {cx:.1f},{hps_y + nd*1.9:.1f} {cx + nw/2:.1f},{hps_y:.1f}' fill='none' stroke='{INK}' stroke-width='1.2'/>")
        p.append(f"<path d='M {cx - nw/2 - rib*0.15:.1f},{hps_y - rib*0.0:.1f} Q {cx:.1f},{hps_y + nd*1.9 + rib*1.7:.1f} {cx + nw/2 + rib*0.15:.1f},{hps_y:.1f}' fill='none' stroke='{INK}' stroke-width='1.2' stroke-dasharray='4 3'/>")
    # shoulder / armhole seams (drop shoulder)
    for (sx, sy), (ax, ay) in [(lS, lA), (rS, rA)]:
        p.append(f"<line x1='{sx:.1f}' y1='{sy:.1f}' x2='{ax:.1f}' y2='{ay:.1f}' stroke='{INK}' stroke-width='1.2'/>")
    # cuff ribs / hems
    for C1, C2, sign in [(lC1, lC2, -1), (rC1, rC2, 1)]:
        import math as m
        # inset line parallel to cuff, toward shoulder
        ux, uy = sign * m.sin(ang), m.cos(ang)
        ins = (g['cuff'] if kind == 'hoodie' else 1.0) * S
        a = (C1[0] - ux * ins, C1[1] - uy * ins); b = (C2[0] - ux * ins, C2[1] - uy * ins)
        p.append(f"<line x1='{a[0]:.1f}' y1='{a[1]:.1f}' x2='{b[0]:.1f}' y2='{b[1]:.1f}' stroke='{INK}' stroke-width='1.2' stroke-dasharray='{'none' if kind=='hoodie' else '4 3'}'/>")
        if kind == 'hoodie':
            for t in range(1, 9):
                f = t / 9
                q1 = (a[0] + (C1[0] - a[0]) * 0 + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
                q2 = (C1[0] + (C2[0] - C1[0]) * f, C1[1] + (C2[1] - C1[1]) * f)
                p.append(f"<line x1='{q1[0]:.1f}' y1='{q1[1]:.1f}' x2='{q2[0]:.1f}' y2='{q2[1]:.1f}' stroke='{INK}' stroke-width='0.6'/>")
    # hem
    if kind == 'hoodie':
        hr = g['hem_rib'] * S
        p.append(f"<line x1='{xL:.1f}' y1='{hem_y - hr:.1f}' x2='{xR:.1f}' y2='{hem_y - hr:.1f}' stroke='{INK}' stroke-width='1.2'/>")
        n = 40
        for i in range(1, n):
            x = xL + (xR - xL) * i / n
            p.append(f"<line x1='{x:.1f}' y1='{hem_y - hr:.1f}' x2='{x:.1f}' y2='{hem_y:.1f}' stroke='{INK}' stroke-width='0.5'/>")
    else:
        p.append(f"<line x1='{xL:.1f}' y1='{hem_y - 1.0*S:.1f}' x2='{xR:.1f}' y2='{hem_y - 1.0*S:.1f}' stroke='{INK}' stroke-width='1.2' stroke-dasharray='4 3'/>")
    geo = dict(xL=xL, xR=xR, hps=hps_y, hem=hem_y, arm=arm_y, shL=shL, shR=shR, sh_y=sh_y, lC1=lC1, lC2=lC2, lS=lS, nd=nd, nw=nw)
    return '\n'.join(p), geo


def hood(g, cx, top, view):
    nw = g['neck_w'] * S
    hh = g['hood_h'] * S
    w = nw * 1.45
    if view == 'front':
        d = (f"M {cx - nw/2:.1f},{top:.1f} C {cx - w/2 - 0.6*S:.1f},{top - hh*0.35:.1f} {cx - w/2:.1f},{top - hh:.1f} {cx:.1f},{top - hh*1.02:.1f} "
             f"C {cx + w/2:.1f},{top - hh:.1f} {cx + w/2 + 0.6*S:.1f},{top - hh*0.35:.1f} {cx + nw/2:.1f},{top:.1f}")
        inner = (f"M {cx - nw*0.38:.1f},{top + 2.2*S:.1f} C {cx - w*0.42:.1f},{top - hh*0.45:.1f} {cx - w*0.3:.1f},{top - hh*0.88:.1f} {cx:.1f},{top - hh*0.9:.1f} "
                 f"C {cx + w*0.3:.1f},{top - hh*0.88:.1f} {cx + w*0.42:.1f},{top - hh*0.45:.1f} {cx + nw*0.38:.1f},{top + 2.2*S:.1f}")
        s = f"<path d='{d}' fill='white' stroke='{INK}' stroke-width='2'/>"
        s += f"<path d='{inner}' fill='#F3F3F1' stroke='{INK}' stroke-width='1.4'/>"
        # drawcords + eyelets
        for sx in (-1, 1):
            ex = cx + sx * 1.1 * S
            s += f"<circle cx='{ex:.1f}' cy='{top + 1.9*S:.1f}' r='4' fill='white' stroke='{INK}' stroke-width='1.2'/>"
            s += f"<path d='M {ex:.1f},{top + 1.9*S:.1f} q {sx*0.3*S:.1f},{3*S:.1f} {sx*0.1*S:.1f},{6.5*S:.1f}' fill='none' stroke='{INK}' stroke-width='2.4' stroke-linecap='round'/>"
        return s
    d = (f"M {cx - nw/2 - 0.3*S:.1f},{top + 0.6*S:.1f} C {cx - w/2 - 0.8*S:.1f},{top - hh*0.3:.1f} {cx - w/2:.1f},{top - hh:.1f} {cx:.1f},{top - hh*1.02:.1f} "
         f"C {cx + w/2:.1f},{top - hh:.1f} {cx + w/2 + 0.8*S:.1f},{top - hh*0.3:.1f} {cx + nw/2 + 0.3*S:.1f},{top + 0.6*S:.1f} "
         f"Q {cx:.1f},{top + 2.4*S:.1f} {cx - nw/2 - 0.3*S:.1f},{top + 0.6*S:.1f} Z")
    s = f"<path d='{d}' fill='white' stroke='{INK}' stroke-width='2'/>"
    s += f"<line x1='{cx:.1f}' y1='{top - hh*1.0:.1f}' x2='{cx:.1f}' y2='{top + 1.55*S:.1f}' stroke='{INK}' stroke-width='1.2'/>"
    return s


def sheet(kind, title):
    g = LS if kind == 'tee' else HD
    W, H = 2300, 1250
    top = 260 if kind == 'tee' else 520
    cxF, cxB = 575, 1725
    parts = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
             f"<defs><marker id='a' viewBox='0 0 10 10' refX='5' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'><path d='M0,5 L10,0 L10,10 z' fill='{ACC}'/></marker></defs>",
             f"<rect width='{W}' height='{H}' fill='white'/>",
             txt(40, 50, title, 26, INK, 'start', 'bold'),
             txt(40, 78, 'Technical flat · size M shown · drawn to scale (22 px = 1 in) · print box at true size', 14, '#555', 'start')]
    for view, cx in (('front', cxF), ('back', cxB)):
        b, G = body(g, cx, top, view, kind)
        if kind == 'hoodie':
            parts.append(hood(g, cx, top, view))
        parts.append(b)
        if kind == 'hoodie' and view == 'front':
            pw, ph = g['pocket_w'] * S, g['pocket_h'] * S
            py = G['hem'] - g['hem_rib'] * S - ph
            parts.append(f"<path d='M {cx - pw/2:.1f},{py + ph:.1f} L {cx - pw/2 + 1.6*S:.1f},{py:.1f} L {cx + pw/2 - 1.6*S:.1f},{py:.1f} L {cx + pw/2:.1f},{py + ph:.1f}' fill='none' stroke='{INK}' stroke-width='1.4'/>")
            parts.append(f"<path d='M {cx - pw/2 + 1.6*S + 3:.1f},{py + 4:.1f} L {cx - pw/2 + 4:.1f},{py + ph:.1f}' fill='none' stroke='{INK}' stroke-width='0.8' stroke-dasharray='4 3'/>")
        if kind == 'hoodie' and view == 'back' or kind == 'tee' and view == 'front':
            pw, ph = PRINT_BOX['w'] * S, PRINT_BOX['h'] * S
            drop = (6.0 if kind == 'hoodie' else 3.0) * S
            ref_y = G['hps'] + (G['nd'] * 0.95 if kind == 'tee' else 0.95 * 1.0 * S)
            py = ref_y + drop
            parts.append(f"<rect x='{cx - pw/2:.1f}' y='{py:.1f}' width='{pw:.1f}' height='{ph:.1f}' fill='{PRINT}' fill-opacity='0.07' stroke='{PRINT}' stroke-width='1.6' stroke-dasharray='8 5'/>")
            parts.append(txt(cx, py + ph * 0.72 - 8, 'PRINT AREA', 16, PRINT, weight='bold'))
            parts.append(txt(cx, py + ph * 0.72 + 14, f"max {PRINT_BOX['w']:.2f} × {PRINT_BOX['h']:.2f} in", 13, PRINT))
            parts.append(txt(cx, py + ph * 0.72 + 32, 'centred on CF' if kind == 'tee' else 'centred on CB', 13, PRINT))
            # placement dim from HPS
            parts.append(f"<line x1='{cx:.1f}' y1='{ref_y:.1f}' x2='{cx:.1f}' y2='{py:.1f}' stroke='{PRINT}' stroke-width='1.2' marker-start='url(#a)' marker-end='url(#a)'/>")
            parts.append(txt(cx + 10, (ref_y + py) / 2 + 5, f"{drop/S:.1f} in below {'CF' if kind == 'tee' else 'CB'} neck seam", 13, PRINT, 'start'))
        # POMs
        if view == 'front':
            y = G['arm'] + 1.0 * S
            parts.append(dim(G['xL'], y, G['xR'], y, 'A'))   # chest 1" below armhole
            parts.append(dim(G['xL'] - 34, G['hps'], G['xL'] - 34, G['hem'], 'B', side='v'))  # body length HPS
            parts.append(dim(G['xL'], G['hem'] + 34, G['xR'], G['hem'] + 34, 'D'))  # sweep / hem width
        else:
            parts.append(dim(G['shL'], G['sh_y'] - 40, G['shR'], G['sh_y'] - 40, 'E'))   # shoulder width
            lS, lC1 = G['lS'], G['lC1']
            parts.append(dim(lS[0] - 26, lS[1] - 18, lC1[0] - 26, lC1[1] - 18, 'C', side='v'))  # sleeve length
            lC2 = G['lC2']
            parts.append(dim(lC1[0] - 8, lC1[1] + 26, lC2[0] - 8, lC2[1] + 26, 'F'))  # cuff opening
        parts.append(txt(cx, H - 22, view.upper(), 18, INK, weight='bold'))
    legend = ['A  Chest width, 1 in below armhole, edge to edge', 'B  Body length, HPS to hem', 'C  Sleeve length, shoulder seam to cuff edge',
              'D  Hem / sweep width (relaxed)', 'E  Shoulder width, seam to seam', 'F  Cuff opening (relaxed)']
    for i, l in enumerate(legend):
        parts.append(txt(40 + (i % 3) * 540, H - 18 + (i // 3 - 1) * 0, '', 1))
    leg_y = 105
    for i, l in enumerate(legend):
        parts.append(txt(40 + (i % 3) * 540, leg_y + (i // 3) * 20, l, 13, ACC, 'start'))
    parts.append('</svg>')
    return '\n'.join(parts)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, 'flat-longsleeve.svg'), 'w').write(sheet('tee', 'Quote series · long-sleeve tee'))
    open(os.path.join(OUT, 'flat-hoodie.svg'), 'w').write(sheet('hoodie', 'Quote series · pullover hoodie'))
    print('ok')
