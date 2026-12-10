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



GARMENT = np.array([24, 24, 25], np.float32)          # the black blank, as printed in the art files
SHEET = [('fog-mountains', 'fog mountains'), ('night-roses', 'night roses'), ('moon-tide', 'moon tide'),
         ('salt-water', 'salt water'), ('open-country', 'open country'), ('flying-somewhere', 'flying somewhere'),
         ('name-in-the-snow', 'name in the snow'), ('grew-wild', 'grew wild'), ('reach-out', 'reach out')]


def design_art(key):
    """Full print artwork for the black garment, as RGBA."""
    if key == 'reach-out':
        im = np.asarray(Image.open(os.path.join(ROOT, 'designs', 'png', 'reach-out-front-black-red-rose.png')).convert('RGB')).astype(np.float32)
        a = np.clip((np.abs(im - GARMENT).max(-1) - 6) / 30, 0, 1)
        return Image.fromarray(np.dstack([im, a * 255]).astype(np.uint8), 'RGBA')
    return Image.open(os.path.join(ROOT, 'designs', 'png', f'{key}-black.png')).convert('RGBA')


def design_plate(key, w=1200, h=1500, fill=.86):
    """One design on garment black: the 'frame' used in the contact-sheet grid."""
    art = design_art(key)
    bb = art.getbbox(); art = art.crop(bb)
    s = min(fill * w / art.width, fill * h / art.height)
    art = art.resize((int(art.width * s), int(art.height * s)), Image.LANCZOS)
    base = Image.fromarray(vignette(w, h, GARMENT, lift=10).clip(0, 255).astype(np.uint8)).convert('RGBA')
    base.alpha_composite(art, ((w - art.width) // 2, (h - art.height) // 2))
    return base.convert('RGB')


def contact_sheet(dst, cols=3, fw=760, fh=950, gap=56, pad=110):
    """Hero: the nine designs laid out like a photographer's contact sheet, numbered frames."""
    from PIL import ImageDraw, ImageFont
    rows = -(-len(SHEET) // cols)
    W = pad * 2 + cols * fw + (cols - 1) * gap
    H = pad * 2 + rows * (fh + 70) + (rows - 1) * gap
    sheet = Image.fromarray(vignette(W, H, NOIR, lift=6).clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(sheet)
    mono = ImageFont.truetype('/usr/share/fonts/truetype/freefont/FreeSans.ttf', 26)
    ital = ImageFont.truetype(os.path.join(ROOT, 'tools', 'fonts', 'ebg1.ttf'), 34)
    for i, (key, name) in enumerate(SHEET):
        r, c = divmod(i, cols)
        x = pad + c * (fw + gap); y = pad + r * (fh + 70 + gap)
        sheet.paste(design_plate(key, fw, fh, .88), (x, y))
        d.rectangle([x - 1, y - 1, x + fw, y + fh], outline=(58, 55, 52), width=1)
        d.text((x, y + fh + 22), f'{i + 1:02d}', font=mono, fill=(158, 149, 138))
        d.text((x + fw, y + fh + 16), name, font=ital, fill=(237, 230, 220), anchor='ra')
    sheet.save(dst, quality=92)


def fray_detail(dst):
    """Close crop of a torn photo edge from fog mountains (the fray is printed)."""
    art = design_art('fog-mountains')
    bg = Image.fromarray(vignette(art.width, art.height, GARMENT, lift=0).clip(0, 255).astype(np.uint8)).convert('RGBA')
    bg.alpha_composite(art)
    bb = art.getbbox()
    x0 = bb[0] + int(.04 * (bb[2] - bb[0])); y0 = bb[1] - 40
    bg.crop((x0, y0, x0 + 1600, y0 + 2000)).convert('RGB').save(dst, quality=92)


def words_detail(dst):
    """Close crop of the lines on flying somewhere: type set small between two torn frames."""
    art = design_art('flying-somewhere')
    bg = Image.fromarray(vignette(art.width, art.height, GARMENT, lift=0).clip(0, 255).astype(np.uint8)).convert('RGBA')
    bg.alpha_composite(art)
    bg.crop((520, 1730, 2040, 3630)).convert('RGB').save(dst, quality=92)


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    hero(); detail(); mark()
    M = os.path.join(ROOT, 'production', 'printify', 'mockups')
    for a, b in [('reach-out-red-rose-ls-black.jpg', 'plate-reach-out-red-rose.jpg'),
                 ('reach-out-white-rose-ls-black.jpg', 'plate-reach-out-white-rose.jpg'),
                 ('night-roses-xl-hoodie-black-back.jpg', 'plate-night-roses-hoodie.jpg')]:
        plate(os.path.join(M, a), os.path.join(OUT, b))
    print_plate(os.path.join(ROOT, 'designs', 'png', 'night-roses-xl-black.png'), os.path.join(OUT, 'plate-night-roses-hoodie-print.jpg'))
    contact_sheet(os.path.join(OUT, 'contact-sheet-hero.jpg'))
    fray_detail(os.path.join(OUT, 'print-detail-fray.jpg'))
    for key, _ in SHEET:
        design_plate(key).save(os.path.join(OUT, f'design-{key}.jpg'), quality=90)
    print('\n'.join(sorted(os.listdir(OUT))))
