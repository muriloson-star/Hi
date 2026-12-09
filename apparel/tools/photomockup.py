"""Photoreal mockups: map a print's real ink separations onto a photo of a plain garment.

The print follows the fabric: the garment's own folds displace it, its lighting shades the ink, and its knit
texture shows through. Ink comes from the film separations (production/quote-series/separations), so what you
see is what the screen printer will put down, not a flat sticker.

Usage: python3 tools/photomockup.py <job> [...]     (jobs defined in JOBS below)
Base photos: free Pexels photos of plain garments, in production/photos-mockup/bases (see SOURCES.md there).
"""
import os, sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SEP = os.path.join(ROOT, 'production', 'quote-series', 'separations')
BASES = os.environ.get('MOCKUP_BASES', os.path.join(ROOT, 'production', 'photos-mockup', 'bases'))
OUT = os.path.join(ROOT, 'production', 'photos-mockup')

INKS = {'K': (34, 33, 31), 'C1': (205, 198, 182), 'C2': (230, 226, 215)}


def ink_layers(design, garment, films=None):
    """List of (alpha HxW float, rgb) bottom-to-top, cropped to the art's bounding box."""
    if films:
        alphas = [(1 - np.asarray(Image.open(os.path.join(ROOT, f)), np.float32) / 255, rgb) for f, rgb in films]
        tot = np.maximum.reduce([a for a, _ in alphas])
        ys, xs = np.where(tot > 0.02)
        y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
        return [(a[y0:y1, x0:x1], c) for a, c in alphas]
    if garment == 'black':
        files = [(f'{design}-black-ink1-cream.png', 'C2')]
    else:
        files = [(f'{design}-white-ink2-cream.png', 'C1'), (f'{design}-white-ink1-black.png', 'K')]
    alphas = [(1 - np.asarray(Image.open(os.path.join(SEP, f)), np.float32) / 255, INKS[k]) for f, k in files]
    tot = np.maximum.reduce([a for a, _ in alphas])
    ys, xs = np.where(tot > 0.02)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    return [(a[y0:y1, x0:x1], c) for a, c in alphas]


def place(layers, H, W, box):
    """Resize layers into a full-frame canvas at box=(x, y, width_px); height keeps the art's aspect."""
    x, y, w = box
    h0, w0 = layers[0][0].shape
    h = int(round(w * h0 / w0))
    out = []
    for a, c in layers:
        im = Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.LANCZOS)
        full = np.zeros((H, W), np.float32)
        full[y:y + h, x:x + w] = np.asarray(im, np.float32) / 255
        out.append((full, c))
    return out


def render(job):
    base = Image.open(os.path.join(BASES, job['base'])).convert('RGB')
    if job.get('crop'):
        base = base.crop(job['crop'])
    img = np.asarray(base, np.float32) / 255
    H, W = img.shape[:2]
    lum = img @ np.array([0.299, 0.587, 0.114], np.float32)

    # garment mask: pixels of the garment's tone inside a polygon-free bounding region, softened
    if 'rect' in job:  # garment same tone as the backdrop: use the torso rectangle instead
        x0, y0, x1, y1 = job['rect']
        gm = np.zeros((H, W), np.float32); gm[y0:y1, x0:x1] = 1
    else:
        lo, hi = job['garment_lum']
        gm = ((lum >= lo) & (lum <= hi)).astype(np.float32)
        gm = ndi.binary_opening(gm > 0, iterations=3)
        gm = ndi.binary_fill_holes(ndi.binary_closing(gm, iterations=6))
    gm = ndi.gaussian_filter(gm.astype(np.float32), 1.5)

    # fold height field from the photo's own shading (large folds), and local light ratio (shading on ink)
    big = ndi.gaussian_filter(lum, job.get('fold_sigma', 18))
    base_light = ndi.gaussian_filter(lum, job.get('light_sigma', 90))
    shade = (ndi.gaussian_filter(lum, job.get('shade_sigma', 4.0)) + 1e-3) / (base_light + 1e-3)
    shade = np.clip(1 + (shade - 1) * job.get('shade_gain', 1.0), 0.45, 1.6)
    # micro texture: high-pass of the knit, applied faintly through the ink
    sm = ndi.gaussian_filter(lum, 0.9)
    tex = sm - ndi.gaussian_filter(sm, 3.0)
    tex = np.clip(tex / (np.abs(tex).mean() + 1e-6), -2.5, 2.5)

    layers = place(ink_layers(job.get('design'), job.get('garment'), job.get('films')), H, W, job['box'])

    # displacement along the fold gradient (ink drapes with the fabric)
    gy, gx = np.gradient(big)
    k = job.get('disp', 900.0)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    m = job.get('disp_max', 8.0)
    coords = [yy - np.clip(gy * k, -m, m), xx - np.clip(gx * k, -m, m)]

    out = img.copy()
    for a, rgb in layers:
        a = ndi.map_coordinates(a, coords, order=1, mode='constant')
        a = ndi.gaussian_filter(a, job.get('ink_soft', 0.7)) * gm * job.get('opacity', 0.94)
        ink = np.array(rgb, np.float32) / 255
        col = ink[None, None, :] * shade[..., None] ** job.get('shade_gamma', 1.0)
        col = col * (1 + tex[..., None] * job.get('tex_amt', 0.04))
        out = out * (1 - a[..., None]) + np.clip(col, 0, 1) * a[..., None]

    res = Image.fromarray((np.clip(out, 0, 1) * 255).astype(np.uint8))
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, job['name'] + '.jpg')
    res.save(path, quality=92)
    return path


JOBS = {
    'night-roses-hoodie-black-back': dict(
        base='p6311506.jpg', design='night-roses', garment='black', garment_lum=(0.0, 0.16),
        box=(1005, 1475, 630), fold_sigma=26, disp=2600, shade_gain=1.5, shade_gamma=1.0, tex_amt=0.035, ink_soft=0.9, opacity=0.9),
    'fog-mountains-hoodie-black-back': dict(
        base='p6311272.jpg', design='fog-mountains', garment='black', garment_lum=(0.0, 0.16),
        box=(1032, 525, 410), fold_sigma=16, disp=1200, disp_max=5, shade_gain=1.5, tex_amt=0.035, ink_soft=0.8, opacity=0.9),
    'reach-out-longsleeve-black-ice': dict(
        base='p10922907.jpg', rect=(540, 2110, 1560, 3590),
        films=[('production/reach-out/separations/front-ink2-pulse.png', (120, 124, 130)),
               ('production/reach-out/separations/front-ink1-main.png', (168, 214, 255))],
        box=(515, 2150, 950), fold_sigma=14, disp=900, disp_max=5, shade_gain=0.9, shade_sigma=3.0, shade_gamma=0.75,
        light_sigma=120, tex_amt=0.05, ink_soft=0.8, opacity=0.93),
    'reach-out-longsleeve-black-white': dict(
        base='p10922907.jpg', rect=(470, 2110, 1560, 3590),
        films=[('production/reach-out/separations/plain-front-ink1-white.png', (246, 246, 244))],
        box=(515, 2150, 950), fold_sigma=14, disp=900, disp_max=5, shade_gain=0.9, shade_sigma=3.0, shade_gamma=0.75,
        light_sigma=120, tex_amt=0.05, ink_soft=0.8, opacity=0.95),
    'fog-mountains-tee-white-front': dict(
        base='p6311251.jpg', design='fog-mountains', garment='white', rect=(660, 1480, 1580, 3000),
        box=(912, 1640, 565), fold_sigma=20, disp=1800, shade_gain=1.0, tex_amt=0.02, ink_soft=0.8, opacity=0.95),
}

if __name__ == '__main__':
    for name in sys.argv[1:] or list(JOBS):
        print(render(dict(JOBS[name], name=name)))
