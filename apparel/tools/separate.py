"""Screen-print separations for the quote-series (photo-strip) prints.

The art is near-greyscale with a warm cream fringe, so:
  * WHITE garment -> 2 inks: K (warm black) + C (cream).  Per-pixel linear unmixing of
    garment-white / K / C endmembers (sum-to-one, clipped >= 0).
  * BLACK garment -> 1 ink: C (cream) halftone; photo darks = garment shows through.
    The printer adds a choked white underbase from the same positive.

Outputs (per design, 300 dpi, same canvas and registration as the source PNG):
  <out>/<design>-<garment>-<ink>.png   film positive, 8-bit grey, BLACK = 100% ink
  <out>/<design>-<garment>-proof.jpg   simulated print (inks re-composited on the garment colour)
  prints RMS error of the proof vs the original art (ΔRGB, 0-255 scale)

Halftoning (LPI, angle, dot shape) is left to the printer's RIP; positives are continuous tone.
Usage: python3 separate.py fog-mountains night-roses ...   (default: all 8)
"""
import os, sys
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'designs', 'png')
OUT = os.path.join(HERE, '..', 'production', 'quote-series', 'separations')
DESIGNS = ['fog-mountains', 'night-roses', 'salt-water', 'moon-tide', 'open-country',
           'flying-somewhere', 'name-in-the-snow', 'grew-wild']

# Endmembers (sRGB). Garment colours are on-screen stand-ins until lab dips / blank swatches exist.
WHITE_GARMENT = np.array([246, 245, 241], float)
BLACK_GARMENT = np.array([30, 30, 31], float)
INK_K = np.array([34, 33, 31], float)      # photostrip.py PAL['white']['ink']
INK_C_ON_WHITE = np.array([205, 198, 182], float)   # PAL['white']['fab']
INK_C_ON_BLACK = np.array([230, 226, 215], float)   # between PAL['black'] fab and ink


def load(design, garment):
    im = Image.open(os.path.join(SRC, f'{design}-{garment}.png')).convert('RGBA')
    a = np.asarray(im).astype(float)
    alpha = a[..., 3:4] / 255.0
    return im.info.get('dpi', (300, 300)), a[..., :3], alpha


def save_positive(density, path, dpi):
    # film convention: black = ink
    img = Image.fromarray((255 - np.clip(density, 0, 1) * 255).round().astype(np.uint8), 'L')
    img.save(path, dpi=dpi, optimize=True)


def white(design):
    dpi, rgb, alpha = load(design, 'white')
    # composite art over garment so semi-transparent edges unmix correctly
    obs = rgb * alpha + WHITE_GARMENT * (1 - alpha)
    # obs = G + k (K - G) + c (C - G)  -> least squares for (k, c) per pixel
    A = np.stack([INK_K - WHITE_GARMENT, INK_C_ON_WHITE - WHITE_GARMENT], 1)  # 3x2
    pinv = np.linalg.pinv(A)  # 2x3
    kc = (obs - WHITE_GARMENT) @ pinv.T
    kc = np.clip(kc, 0, 1)
    s = kc.sum(-1, keepdims=True)
    kc = np.where(s > 1, kc / np.maximum(s, 1e-9), kc)  # coverage can't exceed 100%
    k, c = kc[..., 0], kc[..., 1]
    proof = WHITE_GARMENT + k[..., None] * (INK_K - WHITE_GARMENT) + c[..., None] * (INK_C_ON_WHITE - WHITE_GARMENT)
    err = np.sqrt(((proof - obs) ** 2).mean())
    save_positive(k, f'{OUT}/{design}-white-ink1-black.png', dpi)
    save_positive(c, f'{OUT}/{design}-white-ink2-cream.png', dpi)
    Image.fromarray(proof.clip(0, 255).astype(np.uint8)).save(f'{OUT}/{design}-white-proof.jpg', quality=88, dpi=dpi)
    return err


def black(design):
    dpi, rgb, alpha = load(design, 'black')
    obs = rgb * alpha + BLACK_GARMENT * (1 - alpha)
    L = obs.mean(-1)
    c = np.clip((L - BLACK_GARMENT.mean()) / (INK_C_ON_BLACK.mean() - BLACK_GARMENT.mean()), 0, 1)
    proof = BLACK_GARMENT + c[..., None] * (INK_C_ON_BLACK - BLACK_GARMENT)
    err = np.sqrt(((proof - obs) ** 2).mean())
    save_positive(c, f'{OUT}/{design}-black-ink1-cream.png', dpi)
    Image.fromarray(proof.clip(0, 255).astype(np.uint8)).save(f'{OUT}/{design}-black-proof.jpg', quality=88, dpi=dpi)
    return err


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for d in (sys.argv[1:] or DESIGNS):
        print(f'{d:18s} white 2-ink RMS err {white(d):5.2f}   black 1-ink RMS err {black(d):5.2f}')
