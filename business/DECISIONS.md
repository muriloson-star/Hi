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
