"""halflight drop 02: darkroom series. Three back prints for black garments, 12x16 in at 300 dpi, transparent PNG.

  keep-the-frames   a 35mm contact-sheet strip with red grease-pencil marks
  halfway           a sunset frame burned by a light leak
  still-developing  a photograph printed as its negative, with safelight-red type

All photos are Pexels (see photos/README.md); each is heavily transformed and combined with original text.
Usage: python3 tools/drop02.py   -> designs/png/drop02-*.png and production/store-art previews
"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, 'photos', 'src')
OUT = os.path.join(ROOT, 'designs', 'png')
PREV = os.path.join(ROOT, 'production', 'store-art')
SERIF_I = os.path.join(HERE, 'fonts', 'ebg0.ttf')
SERIF = os.path.join(HERE, 'fonts', 'ebg1.ttf')
MONO = '/usr/share/fonts/truetype/freefont/FreeMono.ttf'
SANS_B = '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'
W, H = 3600, 4800
CREAM = np.array([236, 230, 214], np.float32)
RED = np.array([206, 32, 44], np.float32)
AMBER = np.array([226, 150, 70], np.float32)
GARMENT = (24, 24, 25)
P = lambda i: os.path.join(SRC, f'pexels-{i}.jpg')


def load_gray(path, box_frac, size):
    """Crop by fractional box (l, t, r, b), resize to size, return 0..1 luminance."""
    im = Image.open(path).convert('L')
    w, h = im.size
    l, t, r, b = box_frac
    im = im.crop((int(l * w), int(t * h), int(r * w), int(b * h))).resize(size, Image.LANCZOS)
    return np.asarray(im, np.float32) / 255


def levels(a, lo, hi, gamma=1.0):
    return np.clip((a - lo) / (hi - lo), 0, 1) ** gamma


def grain(shape, rng, amt=.06, blur=1.2):
    n = rng.normal(0, 1, shape).astype(np.float32)
    n = np.asarray(Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur)), np.float32) / 128 - 1
    return n * amt


class Layer:
    """Premultiplied RGBA accumulator: paint(alpha, rgb) composites 'over'."""
    def __init__(self, w=W, h=H):
        self.rgb = np.zeros((h, w, 3), np.float32); self.a = np.zeros((h, w), np.float32)

    def paint(self, alpha, rgb, x=0, y=0):
        h, w = alpha.shape[:2]
        A = np.clip(alpha, 0, 1)
        sl = (slice(y, y + h), slice(x, x + w))
        col = rgb if rgb.ndim == 3 else np.broadcast_to(rgb, (h, w, 3))
        self.rgb[sl] = col * A[..., None] + self.rgb[sl] * (1 - A[..., None])
        self.a[sl] = A + self.a[sl] * (1 - A)

    def image(self):
        a = self.a[..., None]
        rgb = np.where(a > 1e-4, self.rgb / np.maximum(a, 1e-4) * 1, 0) if False else self.rgb
        out = np.dstack([np.where(a > 1e-4, self.rgb / np.maximum(a, 1e-4), 0), self.a[..., None] * 255])
        return Image.fromarray(out.clip(0, 255).astype(np.uint8), 'RGBA')


def text_mask(lines, font, size, spacing=1.25, align='left', track=0.0):
    f = ImageFont.truetype(font, size)
    asc, desc = f.getmetrics(); lh = int(size * spacing)
    widths = [f.getlength(l) + track * size * max(len(l) - 1, 0) for l in lines]
    Wt = int(max(widths)) + 20; Ht = lh * (len(lines) - 1) + asc + desc + 20
    m = Image.new('L', (Wt, Ht), 0); d = ImageDraw.Draw(m)
    for i, (l, wl) in enumerate(zip(lines, widths)):
        x = 10 if align == 'left' else int((Wt - wl) / 2) if align == 'center' else int(Wt - 10 - wl)
        if track:
            for ch in l:
                d.text((x, 10 + i * lh), ch, font=f, fill=255); x += f.getlength(ch) + track * size
        else:
            d.text((x, 10 + i * lh), l, font=f, fill=255)
    return np.asarray(m, np.float32) / 255


def rough_stroke(points, width, rng, size):
    """Grease-pencil stroke: jittered polyline with waxy, broken coverage."""
    m = Image.new('L', size, 0); d = ImageDraw.Draw(m)
    for (x0, y0), (x1, y1) in zip(points[:-1], points[1:]):
        d.line((x0, y0, x1, y1), fill=255, width=int(width))
    for (x, y) in points:
        r = width / 2; d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    a = np.asarray(m.filter(ImageFilter.GaussianBlur(1.5)), np.float32) / 255
    wax = 0.78 + grain(a.shape, rng, amt=.9, blur=2.2)          # crayon drags: patchy coverage
    return np.clip(a * np.clip(wax, 0, 1) * 1.15, 0, 1)


# ---------------------------------------------------------------- 1. keep the frames
def keep_the_frames(seed=11):
    rng = np.random.default_rng(seed)
    L = Layer()
    SW = 1380                                  # strip width (35 mm)
    FW, FH = 1120, 746                         # frame 36x24
    GAP = 66
    x0 = (W - SW) // 2; y0 = 120
    frames = [  # (photo, crop box, levels lo/hi/gamma)
        (P(14818545), (.0, .18, 1., .86), (.10, .92, 1.0)),
        (P(3262249), (.0, .10, 1., .95), (.05, .80, 1.1)),
        (P(12186157), (.0, .08, 1., .62), (.08, .95, 1.3)),
        (P(2010627), (.0, .52, 1., .97), (.04, .85, 1.0)),
        (P(2498533), (.0, .18, 1., .70), (.04, .75, 1.0)),
    ]
    fx = x0 + (SW - FW) // 2
    tops = []
    for i, (p, box, (lo, hi, g)) in enumerate(frames):
        fy = y0 + 60 + i * (FH + GAP); tops.append(fy)
        a = levels(load_gray(p, box, (FW, FH)), lo, hi, g)
        a = np.clip(a + grain(a.shape, rng, .05), 0, 1)
        # soft vignette + slight rounded frame corners like a real negative gate
        yy, xx = np.mgrid[0:FH, 0:FW]
        v = 1 - .35 * (((xx - FW / 2) / (FW / 2)) ** 2 + ((yy - FH / 2) / (FH / 2)) ** 2) ** 1.6
        a *= np.clip(v, .55, 1)
        L.paint(a * .97, CREAM, fx, fy)
    strip_h = 60 + len(frames) * (FH + GAP)
    # sprocket holes: printed cream (light through the film), both edges
    pitch = int(SW * 4.75 / 35); hw, hh = 58, 86
    hole = Image.new('L', (hw, hh), 0); ImageDraw.Draw(hole).rounded_rectangle((0, 0, hw - 1, hh - 1), 14, fill=255)
    hole = np.asarray(hole, np.float32) / 255 * .92
    for col in (x0 + 34, x0 + SW - 34 - hw):
        y = y0 + 20
        while y + hh < y0 + strip_h:
            L.paint(hole, CREAM, col, y); y += pitch
    # edge print (amber, like the latent edge codes on film)
    edge_f = 46
    for i, fy in enumerate(tops):
        n = 14 + i
        for txt, yy in ((f'{n}', fy + 8), (f'▸ {n}A', fy + FH // 2 + 40)):
            m = text_mask([txt], SANS_B, edge_f)
            m = np.rot90(m, 1).copy()
            L.paint(m * .9, AMBER, x0 + SW - 34 - hw - 12 - m.shape[1] - 18, yy)
        if i % 2 == 0:
            m = np.rot90(text_mask(['HALFLIGHT 400'], SANS_B, edge_f, track=.12), 1).copy()
            L.paint(m * .9, AMBER, x0 + 34 + hw + 22, fy + 120)
    # red grease pencil: circle the keeper (frame 3), cross out frame 5
    cx, cy = fx + FW / 2, tops[2] + FH / 2
    pts = []
    for k in range(0, 410):
        t = k / 400 * 2 * math.pi * 1.08 - .5
        rx = FW / 2 + 120 + 18 * math.sin(3 * t); ry = FH / 2 + 95 + 14 * math.cos(2 * t)
        pts.append((cx + rx * math.cos(t) + rng.normal(0, 1.6), cy + ry * math.sin(t) + rng.normal(0, 1.6)))
    L.paint(rough_stroke(pts, 30, rng, (W, H)), RED)
    fy = tops[4]
    for (a0, b0, a1, b1) in ((fx + 60, fy + 70, fx + FW - 90, fy + FH - 40), (fx + FW - 70, fy + 90, fx + 80, fy + FH - 60)):
        pts = [(a0 + (a1 - a0) * s + rng.normal(0, 2.2), b0 + (b1 - b0) * s + rng.normal(0, 2.2)) for s in np.linspace(0, 1, 120)]
        L.paint(rough_stroke(pts, 26, rng, (W, H)), RED)
    # a grease-pencil tick-mark note beside the circled frame
    # the line, set small under the strip
    m = text_mask(['keep the frames.', 'lose the rest.'], SERIF_I, 120, 1.18, 'center')
    L.paint(m, CREAM, (W - m.shape[1]) // 2, y0 + strip_h + 90)
    return L.image()


# ---------------------------------------------------------------- 2. halfway
def halfway(seed=21):
    rng = np.random.default_rng(seed)
    L = Layer()
    FW, FH = 3000, 2250
    fx, fy = (W - FW) // 2, 520
    im = Image.open(P(15028210)).convert('RGB')
    w, h = im.size
    box = (0, int(.12 * h), w, int(.12 * h + w * FH / FW))
    if box[3] > h: box = (0, h - int(w * FH / FW), w, h)
    ph = np.asarray(im.crop(box).resize((FW, FH), Image.LANCZOS), np.float32) / 255
    lum = ph @ np.array([.3, .59, .11], np.float32)
    lum = levels(lum, .02, .9, 1.05)
    # print as warm monochrome (cream highlights), then burn a light leak in from the right edge
    yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
    leak = np.clip((xx / FW - .45) / .55, 0, 1) ** 1.6
    blob = np.exp(-(((xx - FW * .93) / (FW * .22)) ** 2 + ((yy - FH * .35) / (FH * .55)) ** 2))
    blob2 = np.exp(-(((xx - FW * .99) / (FW * .10)) ** 2 + ((yy - FH * .80) / (FH * .30)) ** 2))
    burn = np.clip(.75 * leak + .9 * blob + .8 * blob2, 0, 1)
    burn = np.clip(burn + grain(burn.shape, rng, .04, 6), 0, 1)
    col = (lum[..., None] * CREAM)
    orange = np.array([240, 120, 40], np.float32); hot = np.array([255, 224, 170], np.float32); red = np.array([196, 36, 30], np.float32)
    leakcol = np.where(burn[..., None] > .75, hot, np.where(burn[..., None] > .4, orange, red))
    leakcol = red * (1 - burn[..., None]) + orange * burn[..., None]
    leakcol = leakcol * (1 - np.clip((burn[..., None] - .7) / .3, 0, 1)) + hot * np.clip((burn[..., None] - .7) / .3, 0, 1)
    rgb = col * (1 - burn[..., None] * .85) + leakcol * burn[..., None] * .95 + col * burn[..., None] * .15
    alpha = np.clip(lum + burn * .95, 0, 1)
    alpha = np.clip(alpha + grain(alpha.shape, rng, .05), 0, 1)
    # thin film-holder border, burned out where the leak hits
    edge = np.zeros((FH, FW), np.float32); b = 10
    edge[:b, :] = edge[-b:, :] = 1; edge[:, :b] = edge[:, -b:] = 1
    L.paint(alpha, rgb, fx, fy)
    L.paint(edge * .55 * (1 - burn), CREAM, fx, fy)
    m = text_mask(['some days the light', 'only gets in halfway.'], SERIF_I, 128, 1.2, 'left')
    L.paint(m, CREAM, fx - 10, fy + FH + 170)
    n = text_mask(['frame 11'], SANS_B, 46, track=.25)
    L.paint(n * .85, AMBER, fx + FW - n.shape[1] + 10, fy + FH + 60)
    return L.image()


# ---------------------------------------------------------------- 3. still developing
def still_developing(seed=31):
    rng = np.random.default_rng(seed)
    L = Layer()
    FW, FH = 3200, 2140
    fx, fy = (W - FW) // 2, 700
    a = load_gray(P(3401967), (.0, .0, 1., .99), (FW, FH))
    neg = 1 - a                                  # the negative: birds and figure glow
    neg = levels(neg, .30, .97, 1.25)
    neg = np.clip(neg + grain(neg.shape, rng, .06, 1.0), 0, 1)
    # rough developer-tray edge: alpha fades unevenly at the borders
    yy, xx = np.mgrid[0:FH, 0:FW].astype(np.float32)
    d = np.minimum.reduce([xx, FW - xx, yy, FH - yy])
    rim = np.clip((d - 20 + grain((FH, FW), rng, 60, 14)) / 90, 0, 1)
    L.paint(neg * rim, CREAM, fx, fy)
    m = text_mask(['still developing.'], SERIF_I, 210, 1.1, 'left')
    L.paint(m, RED, fx, fy + FH + 150)
    n = text_mask(['safelight only · do not open'], SANS_B, 44, track=.22)
    L.paint(n * .85, RED, fx + 8, fy - 150)
    return L.image()


def preview(art, path, garment=GARMENT, w=1200):
    bg = Image.new('RGBA', art.size, garment + (255,)); bg.alpha_composite(art)
    bg = bg.convert('RGB'); bg.thumbnail((w, w * 4 // 3)); bg.save(path, quality=90)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); os.makedirs(PREV, exist_ok=True)
    for key, fn in (('keep-the-frames', keep_the_frames), ('halfway', halfway), ('still-developing', still_developing)):
        art = fn()
        art.save(os.path.join(OUT, f'drop02-{key}.png'), dpi=(300, 300))
        preview(art, os.path.join(PREV, f'drop02-{key}-preview.jpg'))
        print('wrote', key)


def store_plates():
    """4:5 contact-sheet frames for the store (production/store-art/design-drop02-*.jpg)."""
    import storeart
    orig = storeart.design_art
    storeart.design_art = lambda k: Image.open(os.path.join(OUT, f'{k}.png')).convert('RGBA') if k.startswith('drop02') else orig(k)
    for k in ('keep-the-frames', 'halfway', 'still-developing'):
        storeart.design_plate('drop02-' + k, fill=.8).save(os.path.join(PREV, f'design-drop02-{k}.jpg'), quality=90)
