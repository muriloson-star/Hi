"""Store imagery for the rose storefront: hero rose, print close-ups, dark product plates, mark + favicon.
All art is ours (halftone of a Pexels-licensed rose photo, see photos/LICENSES.md) or Printify's mockups of our drafts."""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'production', 'store-art')
NOIR = np.array([12, 11, 11], np.float32)
VELVET = np.array([20, 17, 18], np.float32)
ROSE = np.array([200, 36, 63], np.float32)
BONE = np.array([237, 230, 220], np.float32)
SRC = os.path.join(ROOT, 'photos', 'src', 'pexels-6616441.jpg')


def halftone(dens, cell, ss=3, angle=45):
    """Anti-aliased round-dot halftone: rendered at ss x, then box-downsampled."""
    h, w = dens.shape
    d = np.asarray(Image.fromarray((dens * 255).astype(np.uint8)).resize((w * ss, h * ss), Image.BILINEAR), np.float32) / 255
    yy, xx = np.mgrid[0:h * ss, 0:w * ss].astype(np.float32)
    c, s = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    u, v = (xx * c + yy * s) / (cell * ss), (-xx * s + yy * c) / (cell * ss)
    dist = np.hypot(u - np.round(u), v - np.round(v))
    m = (dist < np.sqrt(np.clip(d, 0, 1) / math.pi)).astype(np.float32)
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((w, h), Image.BOX), np.float32) / 255


def rose_density(crop, size):
    im = Image.open(SRC).convert('RGB')
    iw, ih = im.size
    im = im.crop((int(crop[0] * iw), int(crop[1] * ih), int(crop[2] * iw), int(crop[3] * ih))).resize(size, Image.LANCZOS)
    a = np.asarray(im, np.float32) / 255
    bloom = np.clip((a[..., 0] - .06) / .72, 0, 1) ** .85
    stem = np.clip((a[..., 1] * 1.3 - .05) / .7, 0, 1) ** .8
    return np.maximum(bloom, stem)


def paint(mask, ink, bg, glow=0):
    h, w = mask.shape
    out = np.ones((h, w, 3), np.float32) * bg
    if glow:   # faint bloom of light behind the flower, like stage light on velvet
        g = ndimage.gaussian_filter(mask, glow) * 0.22
        out = out + (ink - bg) * g[..., None]
    out = out * (1 - mask[..., None]) + ink * mask[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def vignette(w, h, base, lift=8):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.hypot((xx - w * .62) / w, (yy - h * .42) / h)
    return np.ones((h, w, 3), np.float32) * base + (lift * np.clip(1 - r * 1.6, 0, 1) ** 2)[..., None]


def hero():
    # bloom + upper stem, very large: 2600x3000, cell 26 px -> bold, graphic dots
    W, H = 2600, 3000
    d = rose_density((.20, .13, .82, .76), (W, H))
    m = halftone(d, 26)
    paint(m, ROSE, NOIR, glow=60).save(os.path.join(OUT, 'rose-hero.jpg'), quality=90)
    paint(m, BONE, NOIR, glow=60).save(os.path.join(OUT, 'rose-hero-bone.jpg'), quality=90)


def detail():
    des = Image.open(os.path.join(ROOT, 'designs', 'png', 'reach-out-front-black-red-rose.png')).convert('RGB')
    _r = np.asarray(des.crop((1780, 1480, 3480, 3605))).copy()
    _r[(_r.min(-1) > 40) & (_r[..., 0].astype(int) - _r[..., 1] < 30)] = _r[-5, -5]                                                                  # drop the type, keep the bloom
    Image.fromarray(_r).save(os.path.join(OUT, 'print-detail-rose.jpg'), quality=92)          # bloom, dots visible
    _t = np.asarray(des.crop((160, 760, 3420, 1760))).copy()
    _red = (_t[..., 0].astype(int) - _t[..., 1] > 40)                                                  # drop the rose tip
    _t[_red] = _t[5, 5]
    Image.fromarray(_t).resize((3260 * 2 // 5, 1000 * 2 // 5), Image.LANCZOS).save(
        os.path.join(OUT, 'print-detail-type.jpg'), quality=92)                                                 # the words


def plate(src, dst, bg=VELVET):
    """Printify mockup (light studio bg) -> garment on dark velvet with a soft floor shadow."""
    im = np.asarray(Image.open(src).convert('RGB'), np.float32)
    h, w, _ = im.shape
    lum = im.mean(-1)
    light = lum > 88
    lab, n = ndimage.label(light)
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    sizes = ndimage.sum(light, lab, range(n + 1))
    big = np.where(sizes > 700)[0]                      # studio bg incl. gaps between sleeve and body;
    bgm = np.isin(lab, np.union1d(border[border > 0], big[big > 0]))   # halftone print = many tiny pieces
    garment = ndimage.binary_fill_holes(~bgm)
    garment = ndimage.binary_opening(garment, iterations=2)
    a = ndimage.gaussian_filter(garment.astype(np.float32), 1.2)
    base = vignette(w, h, bg, lift=14)
    sh = ndimage.gaussian_filter(np.roll(garment.astype(np.float32), 18, 0), 22) * .55
    base = base * (1 - sh[..., None])
    out = base * (1 - a[..., None]) + im * a[..., None]
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(dst, quality=92)


def mark():
    # compact rose emblem for the header: bloom only, bone dots on transparent
    S = 640
    d = rose_density((.28, .17, .74, .40), (S, int(S * .82)))
    m = halftone(d, 15)
    rgba = np.zeros(m.shape + (4,), np.uint8); rgba[..., :3] = BONE.astype(np.uint8); rgba[..., 3] = (m * 255).astype(np.uint8)
    Image.fromarray(rgba).save(os.path.join(OUT, 'rose-mark-bone.png'))
    f = paint(halftone(rose_density((.28, .15, .74, .42), (192, 192)), 7), ROSE, NOIR)
    f.save(os.path.join(OUT, 'rose-favicon.png'))


def print_plate(src, dst, size=2000, fill=.82, bg=VELVET):
    """Artwork (RGBA print file) laid on a velvet plate - the back print without a flat garment outline."""
    art = Image.open(src).convert('RGBA')
    s = fill * size / max(art.size)
    art = art.resize((int(art.width * s), int(art.height * s)), Image.LANCZOS)
    base = Image.fromarray(vignette(size, size, bg, lift=14).clip(0, 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(art, ((size - art.width) // 2, (size - art.height) // 2))
    base.convert('RGB').save(dst, quality=92)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    hero(); detail(); mark()
    M = os.path.join(ROOT, 'production', 'printify', 'mockups')
    for a, b in [('reach-out-red-rose-ls-black.jpg', 'plate-reach-out-red-rose.jpg'),
                 ('reach-out-white-rose-ls-black.jpg', 'plate-reach-out-white-rose.jpg'),
                 ('night-roses-xl-hoodie-black-back.jpg', 'plate-night-roses-hoodie.jpg')]:
        plate(os.path.join(M, a), os.path.join(OUT, b))
    print_plate(os.path.join(ROOT, 'designs', 'png', 'night-roses-xl-black.png'), os.path.join(OUT, 'plate-night-roses-hoodie-print.jpg'))
    print('\n'.join(sorted(os.listdir(OUT))))
