# Decision log

Running record of research and build decisions for the new single-product brand.
Dates are absolute. "Verified" means the figure was seen at the cited URL; everything else is labelled an estimate.

## 2026-12-05

- **Store audit (read-only).** Store is "Enerzen" (Shopify Basic, USD, America/New_York), primary domain enerzen.us.
  - Live theme: "Copy of pre-built-theme-alt-new" (Dawn-derived prebuilt theme), selling one ACTIVE product: EnerZen Herbal Diffuser ($29.95).
  - An earlier, unfinished attempt at this same mission left a "Lapwell" cordless cat-fountain brand: 2 DRAFT products and an unpublished theme copy with no edits.
  - Shipping: General profile (Asia zone, free) and an "International Shipping" profile that includes the US at $0.00 and $0.01.
- **Guardrail.** The live storefront stays untouched. All new work goes into an unpublished theme, DRAFT products and unpublished pages until the owner approves publishing.
- **Tooling.** The Shopify connector's theme_bash and theme_screenshot tools need re-authorization. Theme files are written instead through the Admin API (`themeFilesUpsert`, unpublished themes only). Visual QA uses the storefront preview link (`?preview_theme_id=`) in headless Chromium.
- **Research method.** A 5-sweep multi-source search (Amazon, TikTok/Instagram, Meta ads plus competitor Shopify stores, supplier marketplaces, demand signals), merged into a 20+ long list. The top 10 are validated (suppliers, competitors, economics, risks), then two independent judges review them: a risk auditor and a direct-response marketer.
- **Theme audit** (unpublished copy 190871208240, read-only). It is an AutoDS "ds-" Dawn derivative and carries over the old brand's content.
  - Things to remove or switch off in the new build:
    - a fake "went viral / stock very limited" product-page alert
    - a "10,000+ others love our products" social-proof block
    - static star ratings and invented review strips
    - a promo popup with a countdown timer
    - product photos used as "as seen in" press logos
    - EnerZen health claims
  - The old brand's Meta Pixel is hard-coded in `layout/theme.liquid`.
  - Missing snippets (`icon-caret`, `icon-discount`) break the header dropdowns and cart discounts.
  - Decision: the new brand theme will use clean, purpose-built sections and keep only the theme's commerce plumbing (cart drawer, product form, variant picker).
- **Product decision: filtered handheld shower head with a replacement-cartridge refill program.**
  - Both independent judges ranked it #1 (47/80 and 55/80). It was the only product found by all 5 sweeps.
  - Why it wins: an AOV of about $59–79 gives break-even ROAS headroom that the $30–40 products lack. Cartridges every 60–90 days create repeat purchases. The used-vs-new cartridge clip is a claims-safe visual hook.
  - Runner-up: a semi-cured gel nail strip kit, rejected for MoCRA cosmetics duties and methacrylate allergy risk.
  - The earlier "Lapwell" cordless cat fountain was dropped upstream: it weighs 0.8–1.5 kg and has a roughly 4,000 mAh lithium battery.
  - Launch conditions set by the judges:
    - a test report for the exact cartridge SKU before any filtration claim
    - California/Colorado/Washington 1.8 gpm compliance, or excluding those states at checkout
    - no skin, hair, health or antimicrobial claims
    - confirmed thread spec plus an NPT adapter
    - pricing re-checked against verified competitors
- **Verification gap.** In Phase 1–2 the shared search budget ran out and supplier/competitor hosts were blocked, so the economics were unverified. Fix: the research environment now allows Amazon, AliExpress, Alibaba, CJ and competitor sites. A Phase 3 supplier agent and a competitor/compliance agent are re-checking every number.
- **Brand name: Alder & Rain.** Alder trees grow by water; "rain" stands for the shower. It is calm and premium and implies no health claim.
  - On 2026-12-05 RDAP returned 404 (unregistered) for `alderandrain.com` and `alderrain.com`.
  - A web search found no "Alder & Rain" brand. Nearest marks: Alder & Ore (lighting), Ash + Rain (blankets), alder (apparel).
  - A formal USPTO class 11 knock-out search is still needed before filing.

## 2026-12-05 / 06 (build and QA)

- **Free US shipping on every order, Alaska and Hawaii included.** Postage sits inside delivered COGS in the financial model.
- **The head does not ship to CA or WA** until the state appliance listings are done. This is enforced by a shipping profile ("US excl. CA, WA"), so checkout offers no rate there. Cartridges ship to all 50 states.
- **Product imagery uses original illustrations.** No supplier photos, no AI photos passed off as real. Replace with real photography after samples.
- **Separate product template for the cartridge** (`product.refill.json`, templateSuffix "refill").
- **QA fix: "Sold out" root cause.** The store's General shipping profile has no fulfilment location, so any product in it reads as unavailable. Our variants now live in two dedicated profiles.
- **Claims fix:** removed "when the chlorine smell comes back", because it implied an untested result.
- **After QA:** products back to Draft and pages unpublished. The connector blocks `publishableUnpublish`; Draft status alone keeps them off the storefront.
- Marketing kit: `marketing/MARKETING.md`. Financial model: `finance/MODEL.md`. QA, checklist and approvals: `LAUNCH.md`.

## 2026-12-06 (rebrand and luxury redesign)

- **Brand renamed to Enerzen** at the owner's request. "Alder & Rain" is retired everywhere: theme, product copy, pages, shipping profile names, theme name, docs.
  - Benefits: no store rename, no second Shopify plan, and enerzen.us is already owned.
  - Risk: the name was previously used on this store for an herbal diffuser. A USPTO knock-out search is still needed (`LAUNCH.md`).
- **Luxury art direction** (owner asked for "more polished, higher quality, like luxury"):
  - Palette: onyx/ivory/bone with a champagne accent.
  - Type: Cormorant headings, Jost body, tracked-capital labels.
  - Square corners, hairline rules, larger spacing.
  - Full-bleed dark hero, centred logo with the menu beneath.
  - Copy tone: "Complimentary US shipping", "The daily ritual, refined." It stays factual, with no new claims.
- **Product imagery: original 3D studio renderings** (three.js, `tools/renders/`) replaced the flat illustrations. They show the product's design, not a photographed sample. The Terms page says images are renderings. Replace them with real photography before paid ads.
- **Handles cleaned:**
  - products: `filtered-shower-head`, `replacement-cartridge`
  - pages: `our-story`, `questions`, `get-in-touch`, `shipping`, `returns`, `privacy`, `terms`
- **Product descriptions shortened** to two short paragraphs. Specs, cartridge stages and install now live in the page sections and tabs, so they are no longer repeated.
- **Theme engineering notes:**
  - The Admin API caps one GraphQL document at 16 KB. The stylesheet is therefore split into `alder.css` (sections) and `alder-base.css` (tokens, type, header, hero), joined by `@import url("alder-base.css?v=N")`.
    - Bump `?v=` after any change to `alder-base.css`, or the CDN serves the cached copy.
    - Theme files cannot be deleted or renamed through the connector, which is why the `alder` file names stay.
  - The theme's mobile header placed the menu drawer in a non-existent grid area, which pushed the menu icon onto its own row. Fixed in CSS (`header-drawer { grid-area: left-icon }` under 990 px).
- **QA (2026-12-06):** all 11 pages returned 200 at 1440 px and 390 px.
  - No Liquid errors, broken images, horizontal overflow or "Alder" text.
  - Variant switch and add-to-cart work: Year Kit $149 in the cart drawer.
  - Afterwards products went back to Draft and pages to unpublished.

## 2026-12-07 (samples for real photos)
- Owner approved the sample order (est. $230–330) to get real product photos. The owner places it from their own accounts; messages and shot list are in `research/05-sample-order.md`.
- Renders stay on the draft store until samples are tested and photographed.
- Before photos go live, the site copy must match the real unit (the handle window may not exist on supplier designs).
- Owner asked for stock photos of a shower head as placeholders in the meantime. Used free Pexels photos (Kaboompics), imported into Shopify Files via URL. They are placeholders only and must be replaced before launch (see LAUNCH.md).

## 2026-12-07 (round 2: new product)
- Owner rejected the filtered shower head and asked for fresh product research. Kept the Enerzen name.
- Research picked a contoured silk sleep mask (`research/r2-01-product-research.md`, suppliers in `research/r2-02-suppliers.md`). Two Draft products were created (The Contour Sleep Mask, Silk Mask Cover), and the draft theme's templates were rewritten for it.
- The owner then set the sleep mask aside too: they want a product people buy **with emotion**. A third research round (emotional and gift products) is running. The sleep-mask products stay as Drafts until the new direction is built; the draft theme will be rewritten again.
- Earplugs were dropped from the mask kit: US rules (40 CFR 211) require a tested NRR on every hearing protector.

## 2026-12-07/08 (round 3: keepsake jewellery, then paused)
- Emotion-led research (`research/r3-01-emotional-products.md`) picked keepsake jewellery: **The Handwriting Necklace** ($79 silver / $99 vermeil) and **The Birth Flower Necklace** ($69–99). Suppliers, compliance (FTC vermeil ≥2.5 µm, CA lead/cadmium) and costs are in `research/r3-02-suppliers.md`. All figures are reported or estimated.
- Built on the draft theme: templates rewritten (`tools/gen_templates.py`), two Draft products (15488382927152, 15488392036656), personalisation via line-item properties (handwriting photo upload, back engraving, birth months/names) tested in cart, with a required-field guard. Unpublished pages (about, contact, shipping, returns) rewritten; personalised pieces final sale with a free remake.
- Variants moved to the "Enerzen — made to order (all US)" shipping profile (renamed from "cartridges"); without a profile they showed Sold out.
- Placeholder Pexels photos of generic jewellery and letters are on the products and sections. **Launch blocker:** they do not show our engraving.
- Theme templates are now uploaded via staged upload + `themeFilesUpsert` with `type: URL`, avoiding the inline size limit.
- 2026-12-08: owner asked to start a **clothing brand** instead. Jewellery products stay Draft; nothing is live.
