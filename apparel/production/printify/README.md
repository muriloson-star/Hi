# Printify print files

Transparent PNGs, 4500 × 5400 px (15 × 18 in at 300 dpi), built by `tools/printify_files.py` from the same films as the screen-print separations, so the art matches exactly.

| File | Use on |
|---|---|
| `reach-out-white-ink-for-black-garment.png` | Black long-sleeve, front (white text only; no signal or pulse) |
| `fog-mountains-cream-ink-for-black-garment.png` | Black long-sleeve or hoodie |
| `night-roses-cream-ink-for-black-garment.png` | Black hoodie, back |
| `fog-mountains-for-white-garment.png` | White long-sleeve, front |

## Steps (in your Printify account; no API connection exists from here)
1. Catalog: filter for an **oversized / drop-shoulder** long-sleeve or hoodie. Check the product's size chart against the baggy targets in `../quote-series/techpack/01-spec-sheet.md` §3 (M chest ≈ 25.5 in long-sleeve, ≈ 26.5 in hoodie).
2. Upload the PNG. Align it to the top-centre of the print area, then drag the top down to about 3 in below the collar (long-sleeve front) or 6 in (hoodie back).
3. Use Printify's mockups to review. Save the product as a **draft**. Don't publish to Shopify or order a sample until you've decided.

**Notes:**
- Printify is print-on-demand: DTG on Printify's own blanks, not our premium screen-printed blanks. Per-unit cost is higher, but there's no minimum.
- The fine fringe on fog-mountains and night-roses may fill in under DTG. Check it in the first sample.

## Drafts created (Dec 9, 2026; Printify shop "My new store", not connected to a sales channel)

Costs are Printify's own base prices returned by its API: free plan, before shipping and Shopify fees. All three are **drafts**: not published, nothing ordered.

| Draft | Blank / provider | Print | Cost (S–XL / 2XL+) | Retail | Gross margin at S–XL |
|---|---|---|---|---|---|
| Reach Out — Oversized LS, Black | Shaka Wear SHMOL oversized, 7.5 oz / Ink Blot | front, white | $23.54 / $26.79 | $64 | 63% |
| Fog Mountains — Oversized LS, White | Shaka Wear SHMOL oversized / Ink Blot | front | $21.02 / $23.72 | $64 | 67% |
| Night Roses — Oversized Hoodie, Black | Next Level 9307 heavyweight oversize / Printify Choice | back, cream | $42.91 / $45.25–46.81 | $98 | 56% |

**Placement:** art at true 300 dpi size (scale 0.9375 on a 4800 px wide area), top edge 1.5 in below the top of the print area. Mockups are in `mockups/`.

**Before a sample order:**
- Check the SHMOL size chart against the baggy targets.
- Check that the fringe holds under DTG.
- Connect the Printify shop to Shopify.

### Update: same day

- **Night Roses XL** (`night-roses-xl-for-black-garment.png`, from `photostrip.py night-roses-xl`) is now on the hoodie draft.
  - Roses fill wider frames, zoomed in, with the shadows lifted.
  - Text is about 1.7x larger.
  - Printed 16 in wide on the back.
- **Reach Out + rose** (`reachout.py`): a single long-stem rose as a coarse halftone rising up the right side. Text unchanged.
  - Red rose: the original Reach Out draft, retitled.
  - White rose: new draft `6b19c34ba5c668104109bbbe`.
