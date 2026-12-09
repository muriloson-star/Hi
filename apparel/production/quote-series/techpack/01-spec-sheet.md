# Quote series: spec sheet and tech pack

Season: first capsule · Route: approved premium blanks, relabelled, screen printed · Status: **pre-sample draft**, v0.1, 2026-12-09

Send this file, the flats (`flats/`) and the film files (`../separations/`) to the printer with every quote request.

Labels used in this document:
- **[measured]** means measured from the artwork files.
- **[verified rule]** means checked against published sources (see `../../00-design-review.md`, Sources).
- **[proposed]** means my specification, to be confirmed by the printer or on the physical sample.

---

## 1. Styles

| Code | Garment | Colourways | Print | Fit intent |
|---|---|---|---|---|
| **QS-LS** | Long-sleeve tee, crew neck | White · Black | Front, centred on CF | **Baggy / oversized:** deep dropped shoulder, wide boxy body, long sleeve that stacks at the wrist |
| **QS-HD** | Pullover hoodie, kangaroo pocket | White (or bone, your call) · Black | Back, centred on CB | **Baggy / oversized:** deep dropped shoulder, wide chest, ribbed hem and cuff that blouse over |

Designs: all 8 quote-series designs are print-ready. They use the same garment and placement and differ only in film.

**Sampling order** (set by the budget; see `../02-sourcing-and-costing.md`):
- **Run 1:** fog mountains on QS-LS white. 2-ink water-based, the lowest-risk print.
- **Run 2:** night roses on QS-HD black. 1 cream ink, after run 1 sells.

Blank candidates are in the sourcing doc:
- QS-LS: Shaka SHMHLS or AS Colour 5081.
- QS-HD: Independent Trading IND5000P.

## 2. Technical flats

| Style | Flat (front + back, to scale, size M) |
|---|---|
| QS-LS | `flats/flat-longsleeve.svg` (`.png` preview) |
| QS-HD | `flats/flat-hoodie.svg` (`.png` preview) |

The print box is drawn at true scale at the maximum art size, 10.15 × 14.70 in.

## 3. Points of measure

All measurements are flat, garment laid smooth, in inches. **Final values come from the selected blank's official size chart, then get checked on the physical fit sample.** The targets below define the fit we're aiming for, so the blank can be judged against them.

| POM | Description | QS-LS target M | QS-HD target M | Tolerance **[proposed]** |
|---|---|---|---|---|
| A | Chest width, 1 in below armhole, edge to edge | 25.5 | 26.5 | ±0.5 |
| B | Body length, HPS to hem | 29.0 | 28.5 | ±0.5 |
| C | Sleeve length, shoulder seam to cuff edge (shorter because the shoulder seam drops) | 23.5 | 23.0 (incl. 3.0 rib) | ±0.5 |
| D | Hem / sweep width (relaxed) | 25.5 | = blank (rib) | ±0.5 |
| E | Shoulder width, seam to seam | 24.0 | 25.0 | ±0.25 |
| F | Cuff opening (relaxed) | 4.5 | 4.75 | ±0.25 |

**Size range:** S–XXL. XS only if the blank offers it.

**Graded chart:** this is taken from the chosen blank. See `02-sourcing-and-costing.md`, which is added when the sourcing results are verified. I will not invent a grade for a garment we are not cutting ourselves.

**How to judge a blank against the target:**
- Chest within 1 in of target at M.
- Body length 28–30 in at M.
- **Baggy check:** chest at least 2.5 in wider than a regular-fit M (about 20.5–22 in). If the oversized blank misses, the fallback is a regular blank sized up 2 (e.g. M wearer gets XL), but that also lengthens the body and sleeve, so confirm on the fit sample.
- Shoulder visibly dropped.

## 4. Fabric

Fabric weight is specified as a numeric GSM target ±5%, measured on finished fabric **[verified rule]**. "Heavyweight" alone means nothing on a spec.

| | QS-LS | QS-HD |
|---|---|---|
| Composition | 100% cotton, ring-spun or combed | Cotton-rich fleece: 100% cotton preferred, 80/20 cotton/poly acceptable |
| Construction | Single jersey | Brushed-back fleece or loopback French terry |
| Weight target **[proposed]** | 220–260 GSM (6.5–7.7 oz/yd²) ±5% | 380–450 GSM (11–13 oz/yd²) ±5% |
| Finish | Pre-shrunk. Garment-dyed acceptable for black. | Pre-shrunk |
| Dimensional change after washing **[proposed]** | ≤5% length and width, tested to ISO 6330 / AATCC 135 or the blank maker's stated figure | same |
| Print surface | Smooth, low-hair face. Required for clean halftones. | Smooth face. Avoid slub or heavily brushed faces. |

**Why 100% cotton:**
- Water-based and discharge inks need cotton to work.
- Polyester content risks dye migration under cream ink on black.

## 5. Colour

**Garment colours.** Use the blank maker's standard **white** and **black**; there is no custom dye at this stage. Approve them from the physical blank, not from a screen. If you choose the bone/ecru hoodie, record the blank maker's colour name here.

**Ink colours.** These are measured from the art and are the targets for the ink drawdown. The printer mixes to the approved physical drawdown, and the nearest Pantone gets picked against a physical Pantone guide, not from these hex values.

| Ink | Used on | Target (sRGB) [measured] | Hex |
|---|---|---|---|
| QS-K (warm near-black) | White garments | 34, 33, 31 | #22211F |
| QS-C1 (warm cream) | White garments | 205, 198, 182 | #CDC6B6 |
| QS-C2 (light cream) | Black garments | 230, 226, 215 | #E6E2D7 |

## 6. Print specification

| | White garment | Black garment |
|---|---|---|
| Method | Screen print, halftone | Screen print, halftone |
| Screens | **2**: QS-K, QS-C1 | **1**: QS-C2 |
| Ink system **[proposed]** | Water-based | Discharge cream (pigment-tinted), or high-opacity water-based cream. Printer advises. Add an underbase only if the strike-off fails on opacity. |
| Print order | C1 first, then K | — |
| Halftone **[verified rule]** | 45–65 LPI. Start at 55 LPI, round or elliptical dot. Printer sets the angle and mesh for their press. | same |
| Art size [measured] | 10.0–10.15 in wide × 13.4–14.7 in tall, depending on design. One size across S–XXL. | same |
| Placement, QS-LS | Top edge of art **3.0 in below the CF neck seam**, centred on CF | same |
| Placement, QS-HD | Top edge of art **6.0 in below the CB neck seam** (hood join), centred on CB | same |
| Placement tolerance **[proposed]** | ±0.25 in vertical and horizontal, ≤2° rotation | same |
| Hand | Soft. No heavy plastisol plate on a 60%-coverage print. | same |

**Film files.** These are 300 dpi. Black = 100% ink, so they are print-ready positives. The printer may re-RIP them to their own halftone; the files are continuous tone, which lets them choose LPI.
- `../separations/<design>-white-ink1-black.png` (QS-K)
- `../separations/<design>-white-ink2-cream.png` (QS-C1)
- `../separations/<design>-black-ink1-cream.png` (QS-C2)
- `*-proof.jpg` shows what the separation should look like printed.

Separations exist for fog mountains and night roses (`python3 tools/separate.py <design>` makes the rest).

**Known production risk.** Some frayed fringe threads measure 0.30–0.47 mm [measured]. That is above the 0.35 mm floor on light garments, but under the 0.7–1.0 mm guidance for light ink on dark garments **[verified rule]**. Expect some fine threads to fill in or drop out on black. Two options:
- accept it as part of the frayed look; or
- thicken the threads to about 0.7 mm. That changes your artwork, so **it needs your approval**.

The strike-off will show which is needed.

## 7. Labels and compliance

US labelling: fibre content, country of origin, and company name **or** RN; origin at the inside centre neck; separate permanent care instructions **[verified rule]**.

| Item | Spec **[proposed]** |
|---|---|
| Original blank label | Remove (tear-away or unpick). Record its fibre, origin and RN details on file for each blank style. |
| Neck label | Tagless printed neck label, 1 screen, small. Shows the brand mark (no name), size, fibre content, **country of origin of the blank** ("Made in ___"), RN, and care symbols with text. Cheapest compliant option at this budget. It must stay legible for the life of the garment, so it is included in the wash test. |
| RN | **Needed**: the labels need a company name or an RN. RNs are free from the FTC (rn.ftc.gov). Applying is your action. |
| Care (draft, confirm against the blank maker's care) | Machine wash cold, inside out. Do not bleach. Tumble dry low or hang dry. Do not iron print. |
| Woven mark label (optional, later run) | Small woven hem or side-seam tab with the mark. Adds a sew-in step and a label MOQ, so it's deferred until after samples. |

## 8. Trims

| | QS-LS | QS-HD |
|---|---|---|
| Neck | Blank's 1×1 rib | Hood as supplied |
| Drawcord | — | As supplied by the blank. If it has none, leave it off (a cleaner look). |
| Pocket | — | Kangaroo pocket as supplied |
| Packaging | Fold, tissue, sticker seal, mailer (Phase 5 pack) | same |

## 9. Testing before bulk **[proposed]**

| Test | Method | Pass |
|---|---|---|
| Wash durability of print and neck label | 5 home washes, inside out, cold, tumble low. Or the printer's ISO 105-C06 / AATCC 61 result if they have one. | No cracking, peeling or noticeable fading. Label legible. |
| Stretch test (cure check) | Stretch the print 1.5× across the widest part | No cracking. Ink does not lift. |
| Shrinkage | Measure A and B before and after 3 washes | ≤5% change |
| Crocking (rub-off) | Rub a white cloth on dry, then damp, print | No visible transfer |

## 10. QC checklist (every piece in a small run)

1. Correct style, colour and size, against the packing list.
2. Measurements A, B and C on 1 piece per size, within tolerance.
3. Print placement within ±0.25 in, and straight.
4. Registration: no visible gap or double edge between K and C1.
5. Halftone is clean: no filled-in shadows or missing highlights against the approved strike-off.
6. Ink coverage is even. No pinholes, smudges, fibrillation spots or ink on other parts of the garment.
7. Cured: passes a light stretch test.
8. Neck label is present, legible, straight and has the correct size.
9. Garment has no holes, stains, broken stitches or shading between panels.
10. Folded, packed and labelled per the Phase 5 packaging spec.

For runs under 100 pieces, inspect **100%**. Set aside rejects with a note.

## 11. Approval gates

Bulk is **not** ordered until every gate is signed off on a physical sample:
- **Blank fit:** chest, length, shoulder and hand feel are right.
- **Strike-off:** colour, halftone, coverage and hand feel are right on both garment colours.
- **Wash test passed.**
- **Photo licences and quote checks are complete.** This is blocking.
- **RN is in hand**, and the label proof is approved.
