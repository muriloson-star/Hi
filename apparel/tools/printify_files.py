"""Print-ready transparent PNGs for Printify's upload/mockup tool (DTG front/back, 300 dpi).
Built from the same film separations used for screen printing, so the art is identical."""
import os
import numpy as np
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'production', 'printify')
CANVAS = (4500, 5400)   # 15 x 18 in @ 300 dpi; check the chosen product's print area in Printify

JOBS = {
    'reach-out-red-rose-for-black-garment': [('production/reach-out/separations/rose-front-ink2-flower.png', (200, 28, 44)),
                                             ('production/reach-out/separations/plain-front-ink1-white.png', (246, 246, 244))],
    'reach-out-white-rose-for-black-garment': [('production/reach-out/separations/rose-front-ink2-flower.png', (246, 246, 244)),
                                               ('production/reach-out/separations/plain-front-ink1-white.png', (246, 246, 244))],
    'reach-out-white-ink-for-black-garment': [('production/reach-out/separations/plain-front-ink1-white.png', (246, 246, 244))],
    'fog-mountains-cream-ink-for-black-garment': [('production/quote-series/separations/fog-mountains-black-ink1-cream.png', (0xCD, 0xC6, 0xB6))],
    'night-roses-cream-ink-for-black-garment': [('production/quote-series/separations/night-roses-black-ink1-cream.png', (0xCD, 0xC6, 0xB6))],
    'fog-mountains-for-white-garment': [('production/quote-series/separations/fog-mountains-white-ink2-cream.png', (0xE6, 0xE2, 0xD7)),
                                         ('production/quote-series/separations/fog-mountains-white-ink1-black.png', (0x22, 0x21, 0x1F))],
}

def build(layers):
    rgb = None
    for path, col in layers:
        a = 1 - np.asarray(Image.open(os.path.join(ROOT, path)).convert('L'), dtype=np.float32) / 255
        if rgb is None:
            rgb = np.zeros(a.shape + (3,), np.float32); alpha = np.zeros(a.shape, np.float32)
        rgb = rgb * (1 - a[..., None]) + np.array(col, np.float32) * a[..., None]
        alpha = alpha + a * (1 - alpha)
    img = np.dstack([rgb, alpha * 255]).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(img, 'RGBA')
    im = im.crop(im.getbbox())
    s = min(CANVAS[0] / im.width, CANVAS[1] / im.height, 1.0)   # never upscale past 300 dpi art
    if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    c = Image.new('RGBA', CANVAS, (0, 0, 0, 0))
    c.paste(im, ((CANVAS[0] - im.width) // 2, 0), im)   # top-centre: Printify's canvas top sits near the collar
    return c

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    import sys
    for name, layers in JOBS.items():
        if sys.argv[1:] and name not in sys.argv[1:]: continue
        p = os.path.join(OUT, name + '.png'); build(layers).save(p, dpi=(300, 300), optimize=True)
        print(p, os.path.getsize(p) // 1024, 'KB')
