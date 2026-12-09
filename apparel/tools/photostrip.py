"""Frayed photo-strip prints: a printed raw-edge photo graphic (not real patches). Original composition.
Photos: Pexels licence (commercial use allowed); here cropped, re-toned, textured, torn and composited
with original text. Credits and transformations: apparel/photos/LICENSES.md.
Text: original lines set in EB Garamond (SIL OFL, see tools/fonts/OFL.txt).
Output: transparent 3600x4800 PNG (12x16 in at 300 dpi), one file per garment colour (DTG/DTF ready).

Print rules (from the print-tech review): no soft shadows or semi-transparent haze, no opaque detail
under 4 px, raw edge and threads at least 15 L* away from the garment colour, hard alpha on black."""
import io, math, os, random
import numpy as np
from PIL import Image, ImageCms, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'photos', 'src')
OUT = os.path.join(HERE, '..', 'designs', 'png'); os.makedirs(OUT, exist_ok=True)
FONT = os.path.join(HERE, 'fonts')
SRGB = ImageCms.ImageCmsProfile(ImageCms.createProfile('sRGB')).tobytes()

# garment-specific palette: raw-edge fabric, thread colour range, thread under-stroke, text ink
PAL = {
    'white': dict(fab=(205, 198, 182), thr=((188, 205), (182, 198), (164, 182)), under=(150, 144, 134), ink=(34, 33, 31)),
    'black': dict(fab=(228, 223, 210), thr=((222, 240), (218, 234), (204, 222)), under=None, ink=(232, 228, 218)),
}

def noise1d(n, rng, octaves=((90, 1.0), (28, .5), (8, .2), (3, .07))):
    out = np.zeros(n)
    for period, amp in octaves:
        k = n // period + 2
        pts = rng.standard_normal(k)
        x = np.arange(n) / period
        i0 = np.floor(x).astype(int); f = x - i0; f = f * f * (3 - 2 * f)
        out += amp * (pts[i0] * (1 - f) + pts[i0 + 1] * f)
    return out / sum(a for _, a in octaves)

def tone(img, shadow, highlight, contrast=1.0, gamma=1.0, fade=0.0, chan=None):
    src = img.getchannel(chan) if chan else img.convert('L')   # e.g. 'R' lifts a red rose out of black
    g = np.asarray(src, dtype=np.float32) / 255.0
    g = np.clip((g - .5) * contrast + .5, 0, 1) ** gamma
    g = fade + (1 - 2 * fade) * g if fade else g
    s, h = np.array(shadow, np.float32), np.array(highlight, np.float32)
    return g[..., None] * (h - s) + s

def canvas_weave(h, w, rng, strength=5):
    """Low-frequency, slightly irregular weave + fine grain (kept coarse so it doesn't moire with DTG halftones)."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    jx = np.repeat(noise1d(h, rng, ((60, 1.0),))[:, None], w, 1) * 6      # wobbly warp
    jy = np.repeat(noise1d(w, rng, ((60, 1.0),))[None, :], h, 0) * 6      # wobbly weft
    weave = np.sin((x + jx) * .35) * np.sin((y + jy) * .35) * strength
    return (weave + rng.normal(0, 5, (h, w)))[..., None]

def wear_mask(h, w, rng, amount=.03):
    """Patchy lightening (worn print / scuffed canvas) in low-frequency blotches."""
    small = rng.random((max(2, h // 90), max(2, w // 90)))
    m = np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), np.float32) / 255
    return np.clip((m - .62) / .38, 0, 1)[..., None] * amount * 255

def band(photo, crop, W, H, seed, garment='white', shadow=(30, 31, 30), highlight=(236, 234, 226), contrast=1.2, gamma=1.0, fade=0.0, chan=None):
    p = PAL[garment]
    rng = np.random.default_rng(seed)
    im = Image.open(os.path.join(SRC, photo)).convert('RGB')
    x0, y0, cw = crop                       # crop left/top as fractions, width fraction; height follows band aspect
    iw, ih = im.size
    cw_px = cw * iw; ch_px = cw_px * H / W
    box = (int(x0 * iw), int(y0 * ih), int(x0 * iw + cw_px), int(y0 * ih + ch_px))
    im = im.crop(box)
    if W / cw_px > 1.1:                     # upscaling: soften JPEG blocking first (grain + weave restore texture)
        im = im.filter(ImageFilter.GaussianBlur(.8))
    im = im.resize((W, H), Image.LANCZOS)
    rgb = tone(im, shadow, highlight, contrast, gamma, fade, chan) + canvas_weave(H, W, rng) + wear_mask(H, W, rng)
    rgb = np.clip(rgb, 0, 255)
    pad = 300
    PW, PH = W + 2 * pad, H + 2 * pad
    def edge_profile(n, amp, s):
        return noise1d(n, np.random.default_rng(seed * 7 + s)) * amp
    top_in = 44 + edge_profile(W, 26, 1); bot_in = 44 + edge_profile(W, 26, 2)
    lef_in = 16 + edge_profile(H, 8, 3); rig_in = 16 + edge_profile(H, 8, 4)
    top_out = 8 + np.abs(edge_profile(W, 22, 5)); bot_out = 8 + np.abs(edge_profile(W, 22, 6))
    yy, xx = np.mgrid[0:H, 0:W]
    photo_m = ((yy > top_in[xx]) & (yy < H - bot_in[xx]) & (xx > lef_in[yy]) & (xx < W - rig_in[yy])).astype(np.float32)
    fabric_m = ((yy > top_out[xx]) & (yy < H - bot_out[xx]) & (xx > 2 + np.abs(edge_profile(H, 4, 7))[yy]) & (xx < W - 2 - np.abs(edge_profile(H, 4, 8))[yy])).astype(np.float32)
    # raw canvas edge with fibre streaks (opaque, garment-specific colour)
    fab = np.array(p['fab'], np.float32) + rng.normal(0, 5, (H, W, 1)) + (np.sin(xx * .9 + rng.normal(0, 1.2, (H, W))) * 5)[..., None]
    pm = np.asarray(Image.fromarray((photo_m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2)), np.float32)[..., None] / 255
    col = rgb * pm + fab * (1 - pm)
    patch = Image.fromarray(np.clip(col, 0, 255).astype(np.uint8)).convert('RGBA')
    patch.putalpha(Image.fromarray((fabric_m * 255).astype(np.uint8)))
    out = Image.new('RGBA', (PW, PH), (0, 0, 0, 0))
    out.alpha_composite(patch, (pad, pad))
    # frayed threads, drawn at 2x and downsampled; every thread >= 3.5 px wide at print size
    S = 2
    th = Image.new('RGBA', (PW * S, PH * S), (0, 0, 0, 0)); d = ImageDraw.Draw(th)
    r = random.Random(seed)
    (r0, r1), (g0, g1), (b0, b1) = p['thr']
    def thread_col():                               # one warm grey per thread: no random colour casts
        t = r.random()
        return (int(r0 + t * (r1 - r0)), int(g0 + t * (g1 - g0)), int(b0 + t * (b1 - b0)), 255)
    def strand(x, y, ang, length, w, wob=.3, step=5):
        pts = [(x, y)]; a = ang
        for _ in range(max(2, int(length / step))):
            a += r.gauss(0, wob); x += math.cos(a) * step; y += math.sin(a) * step; pts.append((x, y))
        if p['under']:
            d.line([((px + 2) * S, (py + 3) * S) for px, py in pts], fill=p['under'] + (255,), width=int(w * S), joint='curve')
        d.line([(px * S, py * S) for px, py in pts], fill=thread_col(), width=int(w * S), joint='curve')
    for edge in ('top', 'bot'):
        prof = top_out if edge == 'top' else bot_out
        sgn = -1 if edge == 'top' else 1
        yat = lambda x: (prof[int(min(max(x, 0), W - 1))] if edge == 'top' else H - prof[int(min(max(x, 0), W - 1))])
        x = 8.0                                     # 1) warp fringe along the cut
        while x < W - 8:
            strand(pad + x, pad + yat(x) - sgn * 6, sgn * math.pi / 2 + r.gauss(0, .16), abs(r.gauss(22, 11)) + 6, r.choice([3.5, 4, 5]), wob=.1, step=4)
            x += r.uniform(6, 11)
        for _ in range(r.randint(4, 7)):            # 2) small tangles
            cx = r.uniform(120, W - 120); cy = yat(cx) + sgn * r.uniform(10, 30)
            for _ in range(r.randint(4, 7)):
                strand(pad + cx + r.gauss(0, 16), pad + cy + r.gauss(0, 9), r.uniform(0, math.tau), r.uniform(35, 90), r.choice([3.5, 4.5]), wob=.45, step=5)
        for _ in range(r.randint(4, 7)):            # 3) long loose threads that hang and kink
            x0 = r.uniform(60, W - 60)
            strand(pad + x0, pad + yat(x0), sgn * math.pi / 2 + r.gauss(0, .3), r.uniform(90, 230), r.choice([4.5, 5.5]), wob=.22, step=6)
    for edge in ('l', 'r'):
        for _ in range(r.randint(18, 28)):
            y = r.uniform(40, H - 40); x = 3 if edge == 'l' else W - 3
            strand(pad + x, pad + y, (math.pi if edge == 'l' else 0) + r.gauss(0, .25), abs(r.gauss(14, 6)) + 5, 3.5, wob=.12, step=4)
    out.alpha_composite(th.resize((PW, PH), Image.LANCZOS))
    return out, pad

def text_block(lines, size, color, align='left', italic=False):
    f = ImageFont.truetype(os.path.join(FONT, 'ebg0.ttf' if italic else 'ebg1.ttf'), size)
    lh = int(size * 1.25)
    wmax = max(f.getbbox(l)[2] for l in lines)
    im = Image.new('RGBA', (wmax + 30, lh * len(lines) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        w = f.getbbox(l)[2]
        x = {'left': 10, 'right': wmax - w + 10, 'center': (wmax - w) // 2 + 10}[align]
        # stroke 1 = a touch more weight so hairlines survive DTG
        d.text((x, 10 + i * lh), l, font=f, fill=color + (255,), stroke_width=1, stroke_fill=color + (255,))
    return im

def compose(name, garment, bands, text=None, marks=True, W=3600, H=4800):
    """bands: (photo, crop, w, h, x, y, seed, kwargs). text: (lines, size, x, y, align)."""
    art = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ink = PAL[garment]['ink']
    for i, (photo, crop, bw, bh, x, y, seed, kw) in enumerate(bands):
        b, pad = band(photo, crop, bw, bh, seed, garment=garment, **kw)
        tilt = random.Random(seed).uniform(-1.2, 1.2)
        b2 = b.rotate(tilt, resample=Image.BICUBIC, expand=True)
        art.alpha_composite(b2, (x - pad - (b2.width - b.width) // 2, y - pad - (b2.height - b.height) // 2))
        if marks:                                   # small frame number in the gutter, like a contact sheet
            m = text_block([f'{i + 1:02d}'], 46, ink, italic=True)
            art.alpha_composite(m, (x + bw - m.width + 10, y + bh + 70))
    if text:
        lines, size, tx, ty, align = text
        t = text_block(lines, size, ink, align)
        art.alpha_composite(t, (tx - (t.width if align == 'right' else 0), ty))
    a = np.asarray(art).copy()
    if garment == 'black':                          # hard alpha: no half-tone halo around the white underbase
        a[..., 3] = np.where(a[..., 3] >= 128, 255, 0)
    a[a[..., 3] == 0, :3] = 0
    art = Image.fromarray(a)
    path = os.path.join(OUT, name + '.png')
    art.save(path, dpi=(300, 300), icc_profile=SRGB, optimize=True)
    return art

DESIGNS = {
    # Fog / pines / sea of clouds. Original text, Dec 2026.
    'fog-mountains': dict(
        bands=[('pexels-1809658.jpg', (.10, .34, .80), 2820, 940, 330, 240, 11, {}),
               ('pexels-928211.jpg', (.0, .50, 1.0), 2700, 820, 560, 1520, 23, {'gamma': .95}),
               ('pexels-2887786.jpg', (.10, .27, .80), 2860, 960, 300, 3330, 37, {'contrast': 1.3, 'gamma': .9})],
        text=(["some days i disappear", "into the fog on purpose.", "the mountains never ask", "where i've been."], 84, 620, 2620, 'left')),
    # Three roses, dark to light. Original text, Dec 2026.
    'night-roses': dict(
        bands=[('pexels-6616441.jpg', (.05, .155, .90), 2820, 940, 330, 240, 41, {'chan': 'R', 'contrast': 1.35, 'gamma': .75}),
               ('pexels-7388193.jpg', (.0, .40, 1.0), 2700, 900, 560, 1520, 53, {'chan': 'R', 'contrast': 1.3, 'gamma': .8}),
               ('pexels-3780365.jpg', (.0, .315, 1.0), 2860, 900, 300, 3390, 67, {'contrast': 1.15})],
        text=(["love it while it blooms.", "keep it when it doesn't."], 88, 620, 2720, 'left')),
}

# --- layouts: same kit, different compositions so a drop doesn't look templated -----------------
# each photo: (file, (x0, y0, cw) crop, tone kwargs)
SLOTS = [(330, 2820), (560, 2700), (300, 2860)]           # staggered band x / width
LAYOUTS = {
    # 2 bands, text, 1 band (fog-mountains / night-roses)
    'split':       dict(ys=[240, 1520, 3330], hs=[940, 860, 940], text_y=2640, text_x=620, align='left'),
    # text first, then three bands
    'text-top':    dict(ys=[960, 2120, 3290], hs=[900, 860, 900], text_y=230, text_x=3260, align='right'),
    # three bands, text at the bottom
    'text-bottom': dict(ys=[220, 1360, 2500], hs=[900, 860, 900], text_y=3720, text_x=600, align='left'),
}

def centre_crop(f, cx, cy, cw, W, H):
    """(cx, cy, cw) centre-based crop -> (x0, y0, cw) clamped inside the photo."""
    iw, ih = Image.open(os.path.join(SRC, f)).size
    chf = cw * iw * H / W / ih
    return (min(max(cx - cw / 2, 0), 1 - cw), min(max(cy - chf / 2, 0), 1 - chf), cw)

def build(key, photos, lines, layout='split', size=84, seed0=0):
    L = LAYOUTS[layout]
    bands = []
    for i, (f, crop, kw) in enumerate(photos):
        W, H = SLOTS[i][1], L['hs'][i]
        if len(crop) == 4:                       # ('c', cx, cy, cw)
            crop = centre_crop(f, crop[1], crop[2], crop[3], W, H)
        bands.append((f, crop, W, H, SLOTS[i][0], L['ys'][i], seed0 + 11 + 12 * i, kw))
    return dict(bands=bands, text=(lines, size, L['text_x'], L['text_y'], L['align']))

# --- drop 02: quote + photo series (photos picked from workflow candidates, quotes checked for originality)
P = lambda i: f'pexels-{i}.jpg'
DESIGNS.update({
    'salt-water': build('salt-water', [
        (P(1996151), ('c', .5, .36, 1.0), {}),
        (P(13008663), ('c', .5, .45, 1.0), {'contrast': 1.25}),
        (P(3396341), ('c', .5, .45, .8), {})],
        ["the horizon looks calm", "from far enough away.", "so do i."], 'text-top', 90, seed0=100),
    'moon-tide': build('moon-tide', [
        (P(596132), ('c', .5, .52, 1.0), {'contrast': 1.1}),
        (P(3262249), ('c', .55, .33, .8), {'contrast': 1.15}),
        (P(2010627), ('c', .5, .72, 1.0), {'contrast': 1.3})],
        ["the moon is far away", "and still moves the sea.", "some love", "works like that."], 'split', 84, seed0=200),
    'open-country': build('open-country', [
        (P(14233053), ('c', .5, .52, 1.0), {'contrast': 1.3, 'gamma': .8}),
        (P(22940233), ('c', .5, .45, 1.0), {'contrast': 1.15}),
        (P(37110159), ('c', .5, .62, 1.0), {'contrast': 1.2})],
        ["some hearts are built", "like open country.", "you can love them.", "you can't fence them."], 'text-bottom', 84, seed0=300),
    'flying-somewhere': build('flying-somewhere', [
        (P(3260289), ('c', .5, .47, 1.0), {'contrast': 1.15}),
        (P(1386454), ('c', .5, .5, 1.0), {}),
        (P(10147661), ('c', .5, .5, 1.0), {'contrast': 1.2})],
        ["everyone i love", "is flying somewhere.", "i hope the sky", "is kind to them."], 'split', 84, seed0=400),
    'name-in-the-snow': build('name-in-the-snow', [
        (P(3788183), ('c', .5, .40, 1.0), {}),
        (P(2310653), ('c', .5, .80, 1.0), {'contrast': 1.2}),
        (P(1751633), ('c', .5, .60, 1.0), {'contrast': 1.25})],
        ["i wrote my name in the snow.", "it's gone now.", "so is that version of me."], 'text-top', 84, seed0=500),
    'grew-wild': build('grew-wild', [
        (P(1033141), ('c', .5, .55, 1.0), {}),
        (P(15547525), ('c', .5, .5, 1.0), {'contrast': 1.2}),
        (P(139759), ('c', .5, .55, 1.0), {'contrast': 1.15})],
        ["i didn't grow up.", "i grew wild.", "there's a difference."], 'text-bottom', 96, seed0=600),
})

# --- night-roses XL (Dec 2026): bigger, brighter, readable from a distance. 15x18 in canvas, roses fill the
# frames, shadows lifted (lower gamma), text ~1.7x. Same photos, same original text.
XL = dict(W=4500, H=5400)
DESIGNS['night-roses-xl'] = dict(
    bands=[('pexels-6616441.jpg', (.0, .175, 1.0), 4100, 1300, 200, 230, 41, {'chan': 'R', 'contrast': 1.45, 'gamma': .42}),
           ('pexels-7388193.jpg', (.0, .42, 1.0), 3900, 1300, 420, 1760, 53, {'chan': 'R', 'contrast': 1.35, 'gamma': .55}),
           ('pexels-3780365.jpg', (.0, .36, 1.0), 4150, 1300, 170, 3900, 67, {'contrast': 1.3, 'gamma': .7})],
    text=(["love it while it blooms.", "keep it when it doesn't."], 150, 640, 3190, 'left'), size=XL)

if __name__ == '__main__':
    import sys
    only = sys.argv[1:] or list(DESIGNS)
    for key in only:
        spec = DESIGNS[key]
        for g in ('white', 'black'):
            compose(f'{key}-{g}', g, spec['bands'], spec['text'], **spec.get('size', {}))
            print('done', key, g)
