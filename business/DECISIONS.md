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
