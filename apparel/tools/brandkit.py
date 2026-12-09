"""Brand-identity print artwork for the quote series: tagless neck label, hang tag, seal sticker, insert card.

Writes SVGs (true size in inches, 96 px/in) to production/brand/. Render with: node tools/render_svgs.js production/brand
Fonts: EB Garamond italic (bundled, OFL) for the voice; Inter (OFL) for small legal text.
Placeholders in [brackets] are filled once the blank and RN are known.
"""
import base64, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, 'production', 'brand')
PX = 96
PAPER, INK, CREAM = '#F1EEE8', '#161615', '#CDC6B6'
EBG_I = 'file://' + os.path.join(HERE, 'fonts', 'ebg0.ttf')


def mark(variant):
    with open(os.path.join(ROOT, 'theme', 'assets', f'apparel-mark-{variant}.png'), 'rb') as f:
        return 'data:image/png;base64,' + base64.b64encode(f.read()).decode()


def doc(w_in, h_in, body, bg=None, title=''):
    w, h = w_in * PX, h_in * PX
    pad = 40
    bgrect = f'<rect x="{pad}" y="{pad + 30}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w + 2 * pad}" height="{h + 2 * pad + 50}">
<style>@font-face{{font-family:EBGI;src:url({EBG_I})}}
.v{{font-family:EBGI;font-style:italic}} .s{{font-family:Inter;letter-spacing:.06em}}</style>
<rect width="100%" height="100%" fill="#d9d6d0"/>
<text x="{pad}" y="{pad}" class="s" font-size="13" fill="#555">{title} · {w_in} × {h_in} in, true size at 96 px/in</text>
{bgrect}
<g transform="translate({pad},{pad + 30})">
<rect width="{w}" height="{h}" fill="none" stroke="#999" stroke-dasharray="4 4"/>
{body}
</g></svg>'''


def neck_label(garment, size='M'):
    """Tagless print, inside back neck. Ink = CREAM-ish on black garment, INK on white garment."""
    fg = INK if garment == 'white' else '#E6E2D7'
    bg = '#F6F5F1' if garment == 'white' else '#1E1E1F'
    w, h = 2.6, 2.1
    W = w * PX
    m = mark('ink' if garment == 'white' else 'paper')
    lines = ['100% cotton', 'made in [country of blank]', 'RN [00000]',
             'machine wash cold, inside out', 'do not bleach · tumble dry low', 'do not iron print']
    t = ''.join(f'<text x="{W/2}" y="{118 + i * 13}" text-anchor="middle" class="s" font-size="9.5" fill="{fg}">{l}</text>'
                for i, l in enumerate(lines))
    body = f'''<image href="{m}" x="{W/2 - 38}" y="12" width="76" height="40"/>
<text x="{W/2}" y="92" text-anchor="middle" class="v" font-size="30" fill="{fg}">{size.lower()}</text>
{t}'''
    return doc(w, h, body, bg, f'neck label, {garment} garment, size {size}')


def hang_tag():
    w, h = 2.0, 3.5
    W, H = w * PX, h * PX
    front = f'''<circle cx="{W/2}" cy="22" r="6" fill="none" stroke="{INK}" stroke-width="1"/>
<image href="{mark('ink')}" x="{W/2 - 50}" y="{H/2 - 40}" width="100" height="53"/>
<text x="{W/2}" y="{H - 34}" text-anchor="middle" class="v" font-size="15" fill="{INK}">contact sheet</text>
<text x="{W/2}" y="{H - 18}" text-anchor="middle" class="s" font-size="8" fill="{INK}" opacity=".6">vol. 01</text>'''
    back = f'''<circle cx="{W/2}" cy="22" r="6" fill="none" stroke="{INK}" stroke-width="1"/>
<text x="16" y="62" class="v" font-size="13" fill="{INK}" opacity=".55">01 / 02 / 03</text>
<text x="16" y="92" class="v" font-size="17" fill="{INK}">fog mountains</text>
<text x="16" y="110" class="s" font-size="8.5" fill="{INK}" opacity=".7">long sleeve · white</text>
<text x="16" y="150" class="v" font-size="12.5" fill="{INK}">some days i disappear</text>
<text x="16" y="166" class="v" font-size="12.5" fill="{INK}">into the fog on purpose.</text>
<line x1="16" y1="{H - 96}" x2="{W - 16}" y2="{H - 96}" stroke="{INK}" stroke-width=".5" opacity=".4"/>
<text x="16" y="{H - 78}" class="s" font-size="7.5" fill="{INK}" opacity=".7">[blank weight] gsm · 100% cotton</text>
<text x="16" y="{H - 66}" class="s" font-size="7.5" fill="{INK}" opacity=".7">water-based halftone print</text>
<text x="16" y="{H - 54}" class="s" font-size="7.5" fill="{INK}" opacity=".7">size m</text>
<text x="16" y="{H - 28}" class="s" font-size="7.5" fill="{INK}" opacity=".7">[shop url]</text>'''
    return (doc(w, h, front, PAPER, 'hang tag, front'), doc(w, h, back, PAPER, 'hang tag, back'))


def sticker():
    d = 1.5
    R = d * PX / 2
    body = f'''<circle cx="{R}" cy="{R}" r="{R}" fill="{INK}"/>
<image href="{mark('paper')}" x="{R - 40}" y="{R - 26}" width="80" height="42"/>'''
    return doc(d, d, body, None, 'seal sticker (round)')


def insert_card():
    w, h = 4.0, 6.0
    W, H = w * PX, h * PX
    body = f'''<text x="{W/2}" y="70" text-anchor="middle" class="v" font-size="14" fill="{INK}" opacity=".55">01 / 02 / 03</text>
<text x="{W/2}" y="{H/2 - 20}" text-anchor="middle" class="v" font-size="22" fill="{INK}">keep the frames.</text>
<text x="{W/2}" y="{H/2 + 10}" text-anchor="middle" class="v" font-size="22" fill="{INK}">lose the rest.</text>
<text x="{W/2}" y="{H - 110}" text-anchor="middle" class="s" font-size="9" fill="{INK}" opacity=".7">wash cold, inside out. hang to dry.</text>
<text x="{W/2}" y="{H - 95}" text-anchor="middle" class="s" font-size="9" fill="{INK}" opacity=".7">the print softens and settles with every wear.</text>
<image href="{mark('ink')}" x="{W/2 - 30}" y="{H - 70}" width="60" height="32"/>'''
    return doc(w, h, body, PAPER, 'insert card 4 × 6 in')


def main():
    os.makedirs(OUT, exist_ok=True)
    files = {'neck-label-white.svg': neck_label('white'), 'neck-label-black.svg': neck_label('black'),
             'sticker-seal.svg': sticker(), 'insert-card.svg': insert_card()}
    f, b = hang_tag()
    files['hang-tag-front.svg'], files['hang-tag-back.svg'] = f, b
    for n, s in files.items():
        with open(os.path.join(OUT, n), 'w') as fh:
            fh.write(s)
        print('wrote', n)


if __name__ == '__main__':
    main()
