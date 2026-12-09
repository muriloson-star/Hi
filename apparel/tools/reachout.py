"""'reach out' long-sleeve: print art. Same words and typeface style as requested (neo-grotesk, lowercase);
new concept: a broadcast signal (halftone radio arcs) rising from 'reach out.' and a pulse line that
flatlines, then comes back. Outputs 300 dpi print files (front 12x16 in canvas, sleeve 3.5x18 in canvas).

Usage: python3 tools/reachout.py
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'designs', 'png')
DPI = 300
SANS = '/usr/share/fonts/truetype/freefont/FreeSans.ttf'          # Helvetica-style grotesk (GPL font exception: OK for printed output)

TEXT_BIG = '280,000 suffer'
TEXT_SMALL = ['from depression each year,', 'reach out.']

COLOURWAYS = {
    'black-white-rose': dict(garment=(24, 24, 25), ink=(246, 246, 244), rose=(246, 246, 244)),
    'black-red-rose':   dict(garment=(24, 24, 25), ink=(246, 246, 244), rose=(200, 28, 44)),
    'black-white':  dict(garment=(24, 24, 25), ink=(246, 246, 244), ink2=(246, 246, 244), plain=True),
    # garment, main ink (text + signal), secondary ink (pulse line, sleeve)
    'black-ice':    dict(garment=(28, 28, 29), ink=(168, 214, 255), ink2=(120, 124, 130)),
    'forest-cream': dict(garment=(38, 52, 43), ink=(236, 230, 214), ink2=(150, 168, 140)),
}


def halftone_mask(density, cell):
    """Round-dot halftone of a 0..1 density map (amplitude modulated), at 'cell' px pitch, 45 deg."""
    h, w = density.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    c, s = math.cos(math.radians(45)), math.sin(math.radians(45))
    u, v = (xx * c + yy * s) / cell, (-xx * s + yy * c) / cell
    du, dv = u - np.round(u), v - np.round(v)
    dist = np.sqrt(du * du + dv * dv)                       # 0 at dot centre, ~0.707 at cell corner
    radius = np.sqrt(np.clip(density, 0, 1) / math.pi)      # area-correct dot radius in cell units
    return (dist < radius).astype(np.float32)


def front(cw):
    W, H = 12 * DPI, 16 * DPI
    ink = np.zeros((H, W), np.float32)        # main ink coverage
    ink2 = np.zeros((H, W), np.float32)       # secondary ink coverage

    # ---- type (same set as the reference: big light line, two small lines, left aligned)
    x0, y_big = int(0.9 * DPI), int(4.2 * DPI)
    big = ImageFont.truetype(SANS, int(1.62 * DPI))
    small = ImageFont.truetype(SANS, int(0.56 * DPI))
    t = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(t)
    d.text((x0, y_big), TEXT_BIG, font=big, fill=255, anchor='ls')
    yb = y_big + int(0.66 * DPI)
    for i, line in enumerate(TEXT_SMALL):
        d.text((x0 + int(0.06 * DPI), yb + i * int(0.62 * DPI)), line, font=small, fill=255, anchor='ls')
    text = np.asarray(t, np.float32) / 255
    bbox = d.textbbox((x0, y_big), TEXT_BIG, font=big, anchor='ls')

    # ---- signal: concentric arcs from the end of 'reach out.', fading with distance (halftone)
    ro_w = d.textlength(TEXT_SMALL[1], font=small)
    ox, oy = x0 + ro_w + int(0.35 * DPI), yb + int(0.62 * DPI) - int(0.18 * DPI)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.hypot(xx - ox, yy - oy)
    ang = np.degrees(np.arctan2(-(yy - oy), xx - ox))       # 0 = right, 90 = up
    sector = np.clip(1 - np.abs(ang + 9) / 30, 0, 1) ** 0.5  # fan opening to the right
    pitch = 0.30 * DPI
    ring = np.abs(((r / pitch) % 1) - 0.5) * 2               # 1 at ring centre
    ring = np.clip((ring - 0.6) / 0.4, 0, 1)
    fade = np.clip(1 - r / (3.9 * DPI), 0, 1) ** 0.9
    dens = ring * sector * fade * (r > 0.25 * DPI)
    arcs = halftone_mask(dens * 1.05, 0.055 * DPI) * (dens > 0.04)
    # keep the type clean: knock the signal out around the letters
    from scipy import ndimage as ndi
    keep_out = ndi.binary_dilation(text > 0.3, iterations=int(0.08 * DPI))
    arcs[keep_out] = 0
    arcs[: y_big + int(0.32 * DPI)] = 0      # stay below the big line
    # small solid source dot
    src = (np.hypot(xx - ox, yy - oy) < 0.09 * DPI).astype(np.float32)

    # ---- pulse line: flat across, flatlines, then one beat back to life, under the text block
    py = yb + int(1.9 * DPI)
    pts = []
    x_end = W - int(0.7 * DPI)
    beat_x = x0 + int(7.2 * DPI)
    for x in range(x0, x_end, 4):
        u = (x - beat_x) / DPI
        y = py
        if -0.35 < u < 0.9:
            # P-QRS-T shape
            y -= 0.16 * DPI * math.exp(-((u + 0.25) / 0.07) ** 2)
            y += 0.22 * DPI * math.exp(-((u - 0.02) / 0.025) ** 2)
            y -= 1.35 * DPI * math.exp(-((u - 0.1) / 0.03) ** 2)
            y += 0.45 * DPI * math.exp(-((u - 0.19) / 0.035) ** 2)
            y -= 0.28 * DPI * math.exp(-((u - 0.55) / 0.1) ** 2)
        pts.append((x, y))
    pl = Image.new('L', (W, H), 0)
    ImageDraw.Draw(pl).line(pts, fill=255, width=int(0.035 * DPI), joint='curve')   # ~0.9 mm line
    pulse = np.asarray(pl, np.float32) / 255
    # fade the flat lead-in like a monitor trace
    lead = np.clip((xx - x0) / (2.5 * DPI), 0.25, 1)
    pulse_lead = halftone_mask(pulse * lead, 0.05 * DPI) * (pulse > 0.5)
    pulse = np.where(xx < x0 + 2.5 * DPI, pulse_lead, pulse)

    ink = np.maximum.reduce([text, arcs, src])
    ink2 = pulse
    return ink, ink2, (W, H), text


def sleeve():
    """Left sleeve, running down from shoulder: a column of signal bars, 1 bar lit (main ink), rest outline."""
    W, H = int(3.5 * DPI), int(18 * DPI)
    a = Image.new('L', (W, H), 0); b = Image.new('L', (W, H), 0)
    da, db = ImageDraw.Draw(a), ImageDraw.Draw(b)
    n = 4; bw = int(0.42 * DPI); gap = int(0.2 * DPI); base = int(3.2 * DPI)
    x = (W - (n * bw + (n - 1) * gap)) // 2
    for i in range(n):
        hgt = int((0.45 + i * 0.42) * DPI)
        box = [x + i * (bw + gap), base - hgt, x + i * (bw + gap) + bw, base]
        if i == 0:
            da.rectangle(box, fill=255)
        else:
            db.rectangle(box, outline=255, width=int(0.035 * DPI))
    return np.asarray(a, np.float32) / 255, np.asarray(b, np.float32) / 255, (W, H)


ROSE = os.path.join(ROOT, 'photos', 'src', 'pexels-6616441.jpg')    # long-stem rose on black (Pexels licence)


def flower(text, W, H):
    """One long-stem rose rising up the right side, as a coarse round-dot halftone (1 ink, screen/DTG safe).
    Bloom sits just under the headline, right of the small lines; stem runs to the bottom of the print."""
    im = Image.open(ROSE).convert('RGB')
    iw, ih = im.size
    im = im.crop((int(.25 * iw), int(.165 * ih), int(.78 * iw), ih))
    tw = int(5.6 * DPI); th = int(tw * im.height / im.width)
    a = np.asarray(im.resize((tw, th), Image.LANCZOS), np.float32) / 255
    bloom = np.clip((a[..., 0] - .06) / .72, 0, 1) ** .85    # petal shading from R, contrast kept
    stem = np.clip((a[..., 1] * 1.3 - .05) / .7, 0, 1) ** .8  # green stem from G
    d = np.maximum(bloom, stem)
    x, y = int(6.2 * DPI), int(4.95 * DPI)
    th = min(th, H - y - int(.15 * DPI)); d = d[:th]
    dens = np.zeros((H, W), np.float32); dens[y:y + th, x:x + tw] = d[:, :min(tw, W - x)]
    dots = halftone_mask(dens, 0.05 * DPI) * (dens > .05)
    # keep the type clean: knock the dots out 0.12 in around every letter
    keep = Image.fromarray((text * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(2 * int(.12 * DPI) + 1))
    return dots * (1 - np.asarray(keep, np.float32) / 255)


def compose(layers, size, garment):
    W, H = size
    out = np.ones((H, W, 3), np.float32) * np.array(garment, np.float32)
    for cov, rgb in layers:
        out = out * (1 - cov[..., None]) + np.array(rgb, np.float32) * cov[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def save_film(cov, path):
    Image.fromarray(((1 - cov) * 255).astype(np.uint8)).save(path, dpi=(DPI, DPI))   # black = ink


def main():
    os.makedirs(OUT, exist_ok=True)
    sep = os.path.join(ROOT, 'production', 'reach-out', 'separations'); os.makedirs(sep, exist_ok=True)
    f1, f2, fs, ftext = front(None)
    save_film(ftext, os.path.join(sep, 'plain-front-ink1-white.png'))
    s1, s2, ss = sleeve()
    save_film(f1, os.path.join(sep, 'front-ink1-main.png')); save_film(f2, os.path.join(sep, 'front-ink2-pulse.png'))
    save_film(s1, os.path.join(sep, 'sleeve-ink1-main.png')); save_film(s2, os.path.join(sep, 'sleeve-ink2-outline.png'))
    rose = flower(ftext, *fs)
    save_film(rose, os.path.join(sep, 'rose-front-ink2-flower.png'))
    for name, cw in COLOURWAYS.items():
        if 'rose' in cw:
            compose([(rose, cw['rose']), (ftext, cw['ink'])], fs, cw['garment']).save(os.path.join(OUT, f'reach-out-front-{name}.png'), dpi=(DPI, DPI))
            print('wrote', name); continue
        if cw.get('plain'):   # text only: no signal, no pulse, no sleeve print
            compose([(ftext, cw['ink'])], fs, cw['garment']).save(os.path.join(OUT, f'reach-out-front-{name}.png'), dpi=(DPI, DPI))
            print('wrote', name); continue
        compose([(f2, cw['ink2']), (f1, cw['ink'])], fs, cw['garment']).save(os.path.join(OUT, f'reach-out-front-{name}.png'), dpi=(DPI, DPI))
        compose([(s2, cw['ink2']), (s1, cw['ink'])], ss, cw['garment']).save(os.path.join(OUT, f'reach-out-sleeve-{name}.png'), dpi=(DPI, DPI))
        print('wrote', name)


if __name__ == '__main__':
    main()
