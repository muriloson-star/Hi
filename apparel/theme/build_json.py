"""Builds the apparel theme's JSON templates/settings from the backed-up Enerzen draft files."""
import json, re, os
SRC = os.path.dirname(os.path.abspath(__file__)) + '/src'
def load(p):
    s = open(f'{SRC}/{p}').read()
    head = ''
    if s.lstrip().startswith('/*'):
        i = s.index('*/') + 2; head = s[:i] + '\n'; s = s[i:]
    return head, json.loads(s)
def save(p, head, obj):
    open(f'{SRC}/{p}', 'w').write(head + json.dumps(obj, indent=2, ensure_ascii=False) + '\n')
IMG = lambda n: f'shopify://shop_images/{n}'

# ---------- settings_data ----------
head, d = load('config/settings_data.json'); c = d['current']
c.update({
  'logo': IMG('apparel-mark-ink.png'), 'logo_width': 100, 'favicon': IMG('apparel-favicon.png'),
  'colors_solid_button_labels': '#F1EEE8', 'colors_accent_1': '#161615', 'colors_accent_2': '#161615',
  'colors_text': '#161615', 'colors_outline_button_labels': '#161615',
  'colors_background_1': '#F1EEE8', 'colors_background_2': '#E5E1D9',
  'brand_headline': 'photographs, flowers, mountains',
  'brand_description': "<p>tees and hoodies printed with frayed photo strips and a few honest lines. no logos across the chest.</p>",
  'enable_cart_upsell_1': False, 'enable_cart_upsell_2': False, 'cart_upsell_1_product': '',
  'enable_cart_progress_bar': False, 'cart_drawer_collection': '',
  'sale_badge_text': 'sale',
})
schemes = {
 'scheme-1': dict(background='#F1EEE8', text='#161615', button='#161615', button_label='#F1EEE8', secondary_button_label='#161615', shadow='#161615'),
 'scheme-2': dict(background='#E5E1D9', text='#161615', button='#161615', button_label='#F1EEE8', secondary_button_label='#161615', shadow='#161615'),
 'scheme-3': dict(background='#161615', text='#F1EEE8', button='#F1EEE8', button_label='#161615', secondary_button_label='#F1EEE8', shadow='#161615'),
 'scheme-4': dict(background='#F1EEE8', text='#161615', button='#161615', button_label='#F1EEE8', secondary_button_label='#161615', shadow='#161615'),
 'scheme-5': dict(background='#232322', text='#F1EEE8', button='#F1EEE8', button_label='#161615', secondary_button_label='#F1EEE8', shadow='#161615'),
}
for k, v in schemes.items():
    c['color_schemes'].setdefault(k, {'settings': {}})['settings'].update(v)
# drop stale per-template overrides kept in settings_data (theme editor caches)
save('config/settings_data.json', head, d)

# ---------- header group ----------
head, h = load('sections/header-group.json')
h['sections']['announcement-bar']['blocks']['announcement_1']['settings'].update(
    text='drop 02 · the quote series · printed to order', link='')
h['sections']['header']['settings'].update(menu='apparel-main', logo_position='middle-left', mobile_logo_position='center',
    color_scheme='scheme-1', menu_color_scheme='scheme-1', display_search=True, padding_top=12, padding_bottom=12)
ann = h['sections']['announcement-bar']
ann.setdefault('settings', {})
ann['settings'].update(color_scheme='scheme-3') if 'color_scheme' in json.dumps(ann) else None
save('sections/header-group.json', head, h)

# ---------- footer group ----------
head, f = load('sections/footer-group.json')
fs = f['sections']['footer']
fs['settings'].update(brand_name='', logo=IMG('apparel-mark-paper.png'), logo_width=110,
    text="<p>the things we don't say out loud, printed small.</p>",
    newsletter_label='new drops and the odd late-night quote', newsletter_button='sign up', color_scheme='scheme-3')
fs['blocks'] = {'menu_1': {'type': 'menu', 'settings': {'heading': 'shop', 'menu': 'apparel-main'}},
                'menu_2': {'type': 'menu', 'settings': {'heading': 'the fine print', 'menu': 'apparel-footer'}}}
fs['block_order'] = ['menu_1', 'menu_2']
save('sections/footer-group.json', head, f)

# ---------- index ----------
head, _ = load('templates/index.json')
WALL = [
 ('fog-mountains-longsleeve-black.jpg', 'fog mountains · black', "some days i disappear\ninto the fog on purpose.\nthe mountains never ask\nwhere i've been."),
 ('night-roses-longsleeve-white.jpg', 'night roses · white', "love it while it blooms.\nkeep it when it doesn't."),
 ('moon-tide-hoodie-black.jpg', 'moon tide · hoodie', "the moon is far away\nand still moves the sea.\nsome love\nworks like that."),
 ('salt-water-longsleeve-white.jpg', 'salt water · white', "the horizon looks calm\nfrom far enough away.\nso do i."),
 ('grew-wild-longsleeve-white.jpg', 'grew wild · white', "i didn't grow up.\ni grew wild.\nthere's a difference."),
 ('fog-mountains-print-flat.jpg', 'the print, up close', "every loose thread\nyou see is ink."),
]
TICK = ["love it while it blooms", "the horizon looks calm from far enough away", "some hearts are built like open country",
        "everyone i love is flying somewhere", "i wrote my name in the snow", "the moon is far away and still moves the sea"]
idx = {'sections': {
 'hero': {'type': 'ap-hero', 'settings': {
    'anchor': 'top', 'label': 'drop 02 · the quote series',
    'quote': "some days i disappear\ninto the fog on purpose.",
    'text': "<p>tees and hoodies printed with three frayed photo strips and one quiet line. flowers, mountains, the sea at night — and no logo across the chest.</p>",
    'image': IMG('drop02-quote-series.jpg'), 'caption': 'drop 02 — six designs, each in white and black',
    'button_label': 'shop the quote series', 'button_link': '/collections/all',
    'button_label_2': 'see the blossom set', 'button_link_2': '/#blossom',
    'color_scheme': 'scheme-3', 'padding_top': 88, 'padding_bottom': 104}},
 'ticker': {'type': 'ds-horizontal-ticker', 'settings': {
    'speed': 2, 'text_spacing': 3, 'text_size': '1.5', 'italic_text': True, 'uppercase_text': False, 'bold_text': False,
    'color_scheme': 'custom', 'custom_colors_background': '#161615', 'custom_gradient_background': '', 'custom_colors_text': '#F1EEE8',
    'padding_top': 16, 'padding_bottom': 20},
    'blocks': {f't{i}': {'type': 'text', 'settings': {'title': t}} for i, t in enumerate(TICK, 1)},
    'block_order': [f't{i}' for i in range(1, len(TICK) + 1)]},
 'wall': {'type': 'ap-quote-wall', 'settings': {
    'anchor': 'quote-series', 'label': 'the quote series',
    'heading': "three frames and a line you'd only say late at night.",
    'intro': "<p>each design pairs three photographs with a few short lines. the torn edges and loose threads are part of the print — nothing to snag, nothing to unravel.</p>",
    'cta': 'see this one', 'columns': 3, 'ratio': '8/9', 'color_scheme': 'scheme-1', 'padding_top': 120, 'padding_bottom': 112},
    'blocks': {f'card{i}': {'type': 'card', 'settings': {'image': IMG(img), 'name': n, 'quote': q, 'link': ''}} for i, (img, n, q) in enumerate(WALL, 1)},
    'block_order': [f'card{i}' for i in range(1, len(WALL) + 1)]},
 'manifesto': {'type': 'ap-manifesto', 'settings': {
    'anchor': 'about', 'mark': IMG('apparel-mark-paper.png'), 'mark_width': 90,
    'quote': "no names across the chest.\njust the things\nwe don't say out loud.",
    'text': "<p>we print photographs and a few honest lines on everyday tees and hoodies, and leave the branding off. what you wear says it for you.</p>",
    'color_scheme': 'scheme-3', 'padding_top': 144, 'padding_bottom': 144}},
 'blossom': {'type': 'ap-feature', 'settings': {
    'anchor': 'blossom', 'image': IMG('plum-blossom-set-heather-grey.jpg'), 'reverse': False,
    'label': 'coming next · the plum blossom set',
    'heading': 'one branch, from the shoulder to the hem.',
    'text': "<p>a zip hoodie and wide-leg sweatpants designed as a pair. a plum bough climbs the hoodie and a second one falls down the leg, with blossoms drawn to look hand-stitched.</p><p>we're still deciding between a printed and a fully embroidered version. the product page will say plainly which one you're buying.</p>",
    'button_label': '', 'button_link': '', 'button_secondary': True,
    'color_scheme': 'scheme-2', 'padding_top': 120, 'padding_bottom': 120},
    'blocks': {'p1': {'type': 'point', 'settings': {'text': 'heather grey or black'}},
               'p2': {'type': 'point', 'settings': {'text': 'pink and ivory blossoms on a pale bark branch'}},
               'p3': {'type': 'point', 'settings': {'text': 'hoodie and sweatpants artwork drawn to line up when worn together'}}},
    'block_order': ['p1', 'p2', 'p3']},
 'detail': {'type': 'ap-feature', 'settings': {
    'anchor': 'detail', 'image': IMG('plum-blossom-detail-heather-grey.jpg'), 'reverse': True,
    'label': 'detail', 'heading': 'five petals, a little pollen, a lot of patience.',
    'text': "<p>every flower in the set is drawn petal by petal, with satin-stitch shading on the branch so it reads like thread from a step away.</p>",
    'button_label': '', 'button_link': '', 'button_secondary': True,
    'color_scheme': 'scheme-1', 'padding_top': 96, 'padding_bottom': 120}},
 'notes': {'type': 'ap-notes', 'settings': {'anchor': 'small-print', 'label': 'the small print', 'color_scheme': 'scheme-1', 'padding_top': 48, 'padding_bottom': 120},
    'blocks': {
      'n1': {'type': 'note', 'settings': {'title': 'printed to order', 'text': '<p>nothing sits in a warehouse. each piece is printed after you order it.</p>'}},
      'n2': {'type': 'note', 'settings': {'title': 'the fray is printed', 'text': '<p>the torn photo edges and loose threads are part of the artwork, printed flat onto the fabric.</p>'}},
      'n3': {'type': 'note', 'settings': {'title': 'shipping, plainly', 'text': '<p>delivery options and costs are shown at checkout before you pay. you get tracking by email once it ships.</p>'}}},
    'block_order': ['n1', 'n2', 'n3']},
 'newsletter': {'type': 'newsletter', 'settings': {'color_scheme': 'scheme-3', 'full_width': True, 'padding_top': 96, 'padding_bottom': 100},
    'blocks': {'h': {'type': 'heading', 'settings': {'heading': 'hear about the next drop', 'heading_size': 'h1'}},
               'p': {'type': 'paragraph', 'settings': {'text': '<p>new designs, restocks and the odd late-night quote. no spam.</p>'}},
               'f': {'type': 'email_form', 'settings': {}}},
    'block_order': ['h', 'p', 'f']},
}, 'order': ['hero', 'ticker', 'wall', 'manifesto', 'blossom', 'detail', 'notes', 'newsletter']}
save('templates/index.json', head, idx)

# ---------- product ----------
head, p = load('templates/product.json')
m = p['sections']['main']
old = m['blocks']
tab = lambda h, body, icon: {'type': 'collapsible_tab', 'settings': {'heading': h, 'content': body, 'icon': icon}}
blocks = {
 'label': {'type': 'text', 'settings': {'text': 'the quote series', 'text_style': 'uppercase'}},
 'title': old.get('title_2', {'type': 'title', 'settings': {}}),
 'price': old.get('price_3', {'type': 'price', 'settings': {}}),
 'variant_picker': old.get('variant_picker_5', {'type': 'variant_picker', 'settings': {'picker_type': 'button'}}),
 'buy_buttons': old.get('buy_buttons_7', {'type': 'buy_buttons', 'settings': {'show_dynamic_checkout': True}}),
 'description': {'type': 'description', 'settings': {}},
 'print': tab('the print', '<p>three photographs and a short quote, printed directly onto the fabric. the frayed edges and loose threads are part of the artwork — printed flat, nothing to snag or trim.</p>', 'shirt'),
 'fit': tab('size & fit', '<p>measurements for each size are listed in the description above. if you are between sizes, size up for a looser fit.</p>', 'ruler'),
 'shipping': tab('shipping', '<p>every piece is printed to order. delivery options, costs and estimated dates are shown at checkout before you pay, and tracking is emailed once it ships.</p>', 'truck'),
 'care': tab('care', '<p>wash cold, inside out. tumble dry low or hang dry. do not iron directly on the print.</p>', 'washing'),
}
for k in ('print', 'fit', 'shipping', 'care'):
    src = old.get('collapsible_tab_10', {}).get('settings', {})
    for key in src:
        blocks[k]['settings'].setdefault(key, src[key])
m['blocks'] = blocks
m['block_order'] = list(blocks)
p['sections'] = {'main': m, 'related': {'type': 'related-products', 'settings': {
    'heading': 'more from the series', 'heading_size': 'h2', 'products_to_show': 4, 'columns_desktop': 4, 'color_scheme': 'scheme-1',
    'image_ratio': 'adapt', 'image_shape': 'default', 'show_secondary_image': True, 'show_vendor': False, 'show_rating': False,
    'columns_mobile': '2', 'padding_top': 48, 'padding_bottom': 96}}}
p['order'] = ['main', 'related']
save('templates/product.json', head, p)

# ---------- collection ----------
head, col = load('templates/collection.json')
col['sections'].pop('collage_4hKNag', None)
col['order'] = [x for x in col['order'] if x != 'collage_4hKNag']
col['sections']['banner']['settings']['color_scheme'] = 'background-1'
g = col['sections']['product-grid']['settings']; g.update(image_ratio='portrait', columns_desktop=3, columns_mobile='2')
save('templates/collection.json', head, col)
print('ok')
