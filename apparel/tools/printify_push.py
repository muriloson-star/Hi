"""Create DRAFT products in Printify from production/printify/*.png. Never publishes, never orders.

Auth: a Network secret on api.printify.com (header Authorization: Bearer <token>), or env var PRINTIFY_API_TOKEN.
  python3 tools/printify_push.py discover          # list oversized / drop-shoulder blueprints + providers
  python3 tools/printify_push.py create BP PP      # make the drafts on blueprint BP, print provider PP
"""
import base64, json, os, sys, urllib.request

API = 'https://api.printify.com/v1'
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FILES = os.path.join(ROOT, 'production', 'printify')

# (title, print file, garment colour wanted, print position, retail USD)
PRODUCTS = [
    ('Reach Out Long Sleeve — Black', 'reach-out-white-ink-for-black-garment.png', 'Black', 'front', 64),
    ('Fog Mountains Long Sleeve — Black', 'fog-mountains-cream-ink-for-black-garment.png', 'Black', 'front', 64),
    ('Night Roses — Black', 'night-roses-cream-ink-for-black-garment.png', 'Black', 'back', 64),
]


def call(method, path, body=None):
    # Token from env var, or none: a Network secret on api.printify.com adds the Authorization header in the proxy.
    tok = os.environ.get('PRINTIFY_API_TOKEN')
    h = {'Content-Type': 'application/json', 'User-Agent': 'apparel-tools'}
    if tok:
        h['Authorization'] = 'Bearer ' + tok
    req = urllib.request.Request(API + path, method=method, data=json.dumps(body).encode() if body else None, headers=h)
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.load(r)


def discover():
    print('shops:', [(s['id'], s['title'], s.get('sales_channel')) for s in call('GET', '/shops.json')])
    keys = ('oversize', 'drop shoulder', 'boxy', 'heavyweight')
    for bp in call('GET', '/catalog/blueprints.json'):
        t = bp['title'].lower()
        if any(k in t for k in keys) and any(g in t for g in ('long sleeve', 'hoodie', 'sweatshirt', 'crewneck', 'tee')):
            pps = call('GET', f"/catalog/blueprints/{bp['id']}/print_providers.json")
            print(bp['id'], bp['title'], '|', bp.get('brand'), bp.get('model'), '| providers:', [(p['id'], p['title']) for p in pps])


def create(bp, pp):
    shop = call('GET', '/shops.json')[0]['id']
    variants = call('GET', f'/catalog/blueprints/{bp}/print_providers/{pp}/variants.json')['variants']
    for title, fn, colour, pos, usd in PRODUCTS:
        vs = [v for v in variants if colour.lower() in json.dumps(v.get('options', {})).lower()]
        if not vs:
            print('skip', title, '- no', colour, 'variant'); continue
        with open(os.path.join(FILES, fn), 'rb') as f:
            img = call('POST', '/uploads/images.json', {'file_name': fn, 'contents': base64.b64encode(f.read()).decode()})
        ids = [v['id'] for v in vs]
        prod = call('POST', f'/shops/{shop}/products.json', {
            'title': title, 'description': 'Draft — not for sale until the sample is approved.',
            'blueprint_id': int(bp), 'print_provider_id': int(pp),
            'variants': [{'id': i, 'price': usd * 100, 'is_enabled': True} for i in ids],
            'print_areas': [{'variant_ids': ids, 'placeholders': [{'position': pos, 'images': [
                {'id': img['id'], 'x': 0.5, 'y': 0.5, 'scale': 1, 'angle': 0}]}]}]})
        print('draft', prod['id'], title, len(ids), 'variants')


if __name__ == '__main__':
    {'discover': lambda: discover(), 'create': lambda: create(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
