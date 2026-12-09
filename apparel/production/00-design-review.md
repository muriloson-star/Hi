# Phase 1: design review and what it takes to manufacture

**Date:** 2026-12-09.

**Scope:** every design in `apparel/designs/` (21 artworks across 3 collections), reviewed from the source files rather than the mockups. Contact sheets are in `production/review/`.

**Status:** nothing has been ordered. No manufacturer has been contacted. No design has been changed.

**Labels:**
- **measured** means computed from the print file by script.
- **verified** means checked against a primary source (sources at the end).
- **estimate** means my judgement.

---

## 0. Summary

| Collection | Designs | Garments | Best decoration | Ready for a tech pack? |
|---|---|---|---|---|
| **Drop 01: graphic** | chrome bloom, gothic rose, wild bloom, sunset peaks, topo peak, plus 5 matching chest marks and the peak cap | Boxy tee ×3, pullover hoodie ×2, cap | Screen print. Vector sources with 2–6 spot colours. Chrome bloom is the exception: it's gradients, so DTG or simulated process. | Artwork: **yes**. Garment spec: **no**. |
| **Drop 02: quote series** | fog mountains, night roses, salt water, moon tide, open country, flying somewhere, name in the snow, grew wild | Long-sleeve tee (front), pullover hoodie (back); white and black | Halftone screen print (2–3 inks) or DTG. The art is near-greyscale, so it separates cleanly. | Artwork: **nearly** (licensing checks outstanding). Garment spec: **no**. |
| **Plum blossom set** | Plum bough on the zip hoodie and the wide-leg pants | Full-zip hoodie and wide-leg sweatpants; heather grey and black | **Real embroidery**, done on cut panels before sewing. This needs cut-and-sew. | Artwork: **yes, as a reference for the digitiser**. Garment spec: **no**. |

**The headline finding:** the artwork is in good shape for production. The **garments don't exist as specifications yet.** There's no pattern, no measurements, no fabric, no trims and no labels. Every mockup was drawn on a generic flat-lay silhouette, and the earlier plan assumed off-the-shelf blanks.

Your brief rules out generic blanks unless you approve them. That makes the garment work in Phase 2 the critical path, not the graphics.

---

## 1. Design-by-design analysis

### 1A. Drop 01: graphic collection

Every source is a **vector SVG**, which is ideal for screen-print separation. Each one has a speckle-grain texture filter that must be flattened into a vector or bitmap distress layer before separation.

Two creams (#EFE7D6 and #F3E9DA) are close enough to merge into a single ink.

| Design | Garment and placement | Print size (measured, 300 dpi) | Colours (measured from SVG) | Fine detail (measured) | Notes |
|---|---|---|---|---|---|
| **Chrome bloom** | Boxy tee. Back print plus chest mark. Washed Black and Bone. | Back 10.1 × 11.4 in. Chest 3.7 × 3.7 in. | 11 greys plus 13 gradients (metallic) | None under 0.5 mm | Gradients mean DTG, or a 4–6 screen simulated-process print. This is the most expensive design to screen print. |
| **Gothic rose** | Pullover hoodie. Back plus chest. Washed Black and Bone. | Back 10.6 × 13.8 in. Chest 2.6 × 3.3 in. | 4 spot (deep red #9E1B22, oxblood #3A0B0E, leaf green #2F4A32, cream) | 0.8% of ink under 0.5 mm | Clean 4-colour screen print. Needs an underbase on Washed Black. |
| **Wild bloom** | Boxy tee. Back plus chest. Bone and Washed Black. | Back 11.3 × 10.8 in. Chest 2.9 × 3.5 in. | 3 spot (marigold #F2B33D, coral #E2604A, sage #8FAF7E) | 1.7% under 0.5 mm, mostly grass tips | 3-colour screen print. The thin stems need a minimum line-weight check. |
| **Sunset peaks** | Boxy tee. Back plus chest. Bone and Washed Black. | Back 9.5 × 11.9 in. Chest 3.3 × 3.4 in. | 5 spot (gold #E0A53B, rust #B4532A, olive #5F6B3B, pine #2F3D2E, cream) | 0.7% under 0.5 mm | Heaviest ink coverage of the collection (75%, measured). It will feel stiff in plastisol, so specify water-based or discharge, or thin the cream panel. |
| **Topo peak** | Pullover hoodie. Back plus chest. Bone and Washed Black. | Back 11.5 × 12.2 in. Chest 3.7 × 3.7 in. | 2 spot (cream, orange #E8733F) | **Highest risk.** 3.6% of the back print and 5.9% of the chest print are under 0.5 mm, and half the chest ink is under 1 mm. | Contour lines are close to the screen-print limit at chest size. Fix: thicken lines to ≥0.5 mm on the chest version. |
| **Peak cap** | Unstructured 6-panel cap. Front embroidery. Black and Stone. | About 4.6 × 2.3 in as drawn, so reduce to about 3.5–4.0 × 1.75–2.0 in, the practical front limit on an unstructured cap | 2 thread colours | Strokes are 5.4 mm (measured), excellent for satin stitch | Embroidery is about 1.7–3.4k stitches (estimate: 1.7 sq in of fill at 1,000–2,000 stitches per sq in). An easy, cheap first sample. |

**Garment colours used in the mockups.** These are on-screen colours that still need matching to a fabric colour standard:
- Bone #E7DFCF
- Washed Black #2B2B2C
- Stone #CFC6B4

### 1B. Drop 02: the quote series (photo-strip)

**Structure.** Every design follows the same system:
- three frayed photo strips;
- `01/02/03` frame marks in italic;
- a lowercase EB Garamond quote, about 8 mm type;
- a 3600 × 4800 px file at 300 dpi, so 12 × 16 in, with about 10 × 13.4–14.7 in of actual artwork (measured).

**Colour.** The art is **almost greyscale** (measured mean saturation 4–9). It has:
- black photo tones;
- a warm cream "fabric" fringe: #CDC6B6 on white garments, #E4DFD2 on black;
- a soft grey shadow under each strip on white garments.

**Production implications:**
- **Screen print as halftone separations.** Measured separations (`quote-series/separations/`) show this needs fewer screens than expected: white garments take **2 inks** (near-black and cream; the grey is a halftone of the black), and black garments take **1 cream ink** (the garment supplies the blacks). Proof error versus the original art is 2–3.5 RGB levels RMS, which is visually identical. The fringe threads are all ≥0.3 mm, and only 1.1% of the ink is under 0.5 mm (measured), so they hold in a halftone.
- **The quote text is the weak point.** Its serif hairlines are the thinnest positive detail in the file. Before sampling, either set the quote at ≥10 mm cap height or use a semibold weight. I'd use the semibold so the layout doesn't change.
- **DTG would reproduce the photos most faithfully** and has no colour-count cost. It is a decoration method, not a blank, so it's still compatible with cut-and-sew garments. Wash durability is the trade-off (see sources).
- **Coverage is about 60% of a 10 × 14 in area** (measured). On a white long-sleeve that's fine. On black it means a large underbase, so specify water-based or discharge ink on 100% cotton black to keep it soft.

**Not cleared for production yet:**
1. **Photo rights.** All 24 photos come from Pexels. They are heavily modified (cropped, toned, torn and combined), which is the condition Pexels sets for products. Still outstanding:
   - photographer names in `photos/LICENSES.md`;
   - a reverse-image search on each photo, to catch stolen uploads;
   - confirming no identifiable person is in frame. Moon tide was already cropped to exclude one.

   This must be done before any money goes into screens or samples.
2. **Quote checks.** Search each quote against USPTO apparel trademarks and the exact phrase online. "i didn't grow up / i grew wild" in particular has not been checked yet.

| Design | Photos (Pexels IDs) | Layout | Quote |
|---|---|---|---|
| Fog mountains | 1809658, 928211, 2887786 | split | some days i disappear… |
| Night roses | 6616441, 7388193, 3780365 | split | love it while it blooms… |
| Salt water | 1996151, 13008663, 3396341 | text-top | the horizon looks calm… |
| Moon tide | 596132, 3262249, 2010627 | split | the moon is far away… |
| Open country | 14233053, 22940233, 37110159 | text-bottom | some hearts are built like open country… |
| Flying somewhere | 3260289, 1386454, 10147661 | split | everyone i love is flying somewhere… |
| Name in the snow | 3788183, 2310653, 1751633 | text-top | i wrote my name in the snow… |
| Grew wild | 1033141, 15547525, 139759 | text-bottom | i didn't grow up. i grew wild… |

**Garments.**
- Long-sleeve tee, front print, in white and black.
- Pullover hoodie, back print, in white and black. Note that a *white* hoodie shows dirt and yellows. A bone or ecru body may sell and wear better. **That's your call, so it's not changed.**

### 1C. Plum blossom set

**Artwork:**
- A procedurally drawn plum bough in an embroidery style: satin-stitched bark and five-petal flowers with stamens and pollen.
- About 7–8 colours in total: two pinks, ivory, a crimson centre, stamen, pollen and two barks.
- One file per garment colour (heather grey or black).

**Placement and size (measured):**
- **Hoodie:** about 4.7 × 10.5 in. The bough climbs one front panel beside the zip.
- **Pants:** about 9.9 × 16.2 in. A second bough falls down one leg.

**Embroidery load (estimate, from the measured fill area at 1,000–2,000 stitches per sq in; real logos with open space average 1,000–1,500):**

| Garment | Fill area | Stitches |
|---|---|---|
| Hoodie | 6.9 sq in | about 7–14k |
| Pants | 17.6 sq in | about 18–35k |

These counts are realistic, not excessive. The 16 in length on the leg is the constraint, not the stitch count:
- It is longer than a standard hoop.
- It can't be embroidered on a finished, sewn leg.

So both pieces should be **panel-embroidered**: embroider the cut front-hoodie panel and the cut leg panel, then sew. That is standard practice, but only a **cut-and-sew factory** (or one partnered with an embroidery house) can do it. Blank-plus-decoration can't.

**Factory deliverables:** a stitch file (DST) digitised from these PNGs, which is a one-time digitising fee, plus a thread colour card, with thread codes chosen against a physical thread chart.

**Garments:**
- Full-zip hoodie with a kangaroo pocket split by the zip.
- Wide-leg sweatpants with an elastic waist and drawcord.

Fabric, weight, fit and trims are all **undefined**.

---

## 2. What is still needed to make each piece for real

| # | Item | Drop 01 | Drop 02 | Blossom | Who does it |
|---|---|---|---|---|---|
| 1 | **Fit reference.** A garment you already like the fit of, or a target measurement set. | needed | needed | needed | **You** (or I propose standard streetwear fits) |
| 2 | Technical flats: front, back and side | needed | needed | needed | Me (Phase 2) |
| 3 | Points-of-measure spec and graded size chart (XS–XXL) | needed | needed | needed | Me, confirmed by the factory's pattern maker |
| 4 | Fabric spec: composition, GSM, knit, finish, shrinkage, colour standard | needed | needed | needed | Me to specify. Factory swatches to confirm. |
| 5 | Garment colour standards: Pantone TCX or lab dips | 3 colours | 2 | 2 | Me to propose codes. **Must be confirmed against a physical swatch.** |
| 6 | Print separations and ink spec (spot colours, halftone LPI, underbase) | needed | needed | — | Me (film-ready files); printer confirms |
| 7 | Embroidery: digitising and thread colours | cap only | — | needed | Digitiser or factory, from my artwork and thread spec |
| 8 | Trims: zip, drawcord, aglets, eyelets, rib, cord locks | hoodie cords | hoodie cords | zip, cords, waist elastic | Me to specify |
| 9 | Labels: woven neck label (mark only, no name), care/content label, size tab | needed | needed | needed | Me to design. **An RN number is needed** (free, rn.ftc.gov), because the labels must name a company or RN. |
| 10 | Packaging and hang tags | needed | needed | needed | Me (Phase 5) |
| 11 | Photo licence diligence | — | **blocking** | — | Me (research). You decide if anything is risky. |
| 12 | Quote and trademark check | — | **blocking** | — | Me (research) |
| 13 | Compliance: fibre/origin/care labels, CA AB 1817 PFAS statement, Prop 65 statement from suppliers | needed | needed | needed | Me to write into the tech pack. Supplier certifies. |

---

## 3. Your decisions (answered 2026-12-09)

| Decision | Your answer | What it means |
|---|---|---|
| Budget for samples plus the first small run | **Under $1,000** | One capsule only. Samples first, then a small run of the approved pieces. Cut-and-sew is out of reach for now. |
| Garment route | **Approved premium blanks** | Heavyweight blanks, relabelled, then screen printed. Your pattern work (and the blossom set, which needs cut-and-sew) waits for a later round. |
| First capsule | **Quote series (photo-strip)** | Long-sleeve tee and pullover hoodie in white and black. The tech pack is in `quote-series/`. |
| Fit reference | **None, so I propose fits** | Boxy heavyweight long-sleeve and relaxed heavyweight hoodie. Final measurements come from the chosen blank's official size chart, checked on the physical sample. |

Still open, and yours to decide:
1. **Thickening the thinnest fringe threads** in the photo-strip art from 0.30–0.47 mm to about 0.7 mm, so they hold on black garments. This changes your artwork, so it needs your yes.
2. **White or bone/ecru hoodie.** Bone hides wear and reads more premium. White matches the long-sleeve exactly.
3. **Which 1–2 designs to sample first** (shortlist in the tech pack).

---

## Sources for the verified rules

The rules above were checked by an independent verification pass. Several pages could only be read via search excerpts because direct fetches were blocked; those are marked *(excerpt)*.

| Rule | Corrected statement used here | Sources |
|---|---|---|
| Pexels photos on products | Allowed only after substantial creative transformation; a filter, colour change, crop or resize is not enough. Branded content and implied endorsement by people shown are barred. No model releases are provided. | pexels.com/license *(excerpt)*; pexels.com/terms-of-service *(excerpt)*; help.pexels.com articles 360042332714 and 360042790573 |
| Screen-print minimum line | ≥0.35 mm (1 pt) positive line on light garments; 0.5–0.7 mm for production-critical, reversed, water-based or discharge; 0.7–1.0 mm over an underbase on darks. Halftones 45–65 LPI, 55 common. | blog.transferexpress.com (tip 4) *(excerpt)*; fmexpressions.com fine-details guide *(excerpt)*; impressionsmagazine.com halftone article; help.screenprinting.com mesh/halftone |
| DTG on black | Needs a white underbase and pretreatment (separate step on most machines). Wash durability depends on pretreat and cure, so specify a test standard (ISO 105-C06 / AATCC 61), not a wash count. | epson.com SC-F2270 FAQ *(excerpt)*; caldera.com DTG explainer; knowledge.polyprintdtg.com wash-fastness |
| Embroidery density | 1,000–2,000 stitches per sq in of fill; satin about 125–200 per running inch. | coats.com *(excerpt)*; chholderby.com estimating stitches *(excerpt)*; help.wilcom.com stitch-count scaling; oesd.com density |
| Cap embroidery size | Structured: up to about 4.0–4.5 × 2.25 in. Unstructured: about 3.5–4.0 × 1.75–2.0 in. | ottocap.com size chart *(excerpt)*; printful.com hat logo guide *(excerpt)*; printify.com digitizing guide *(excerpt)*; help.bonfire.com hat guidelines |
| Fabric weight | "Heavyweight" has no standard: specify a numeric GSM target ±5%, measured on finished fabric. 1 oz/yd² ≈ 33.9 GSM. | printful.com t-shirt weight guide *(excerpt)*; makersrow.com GSM explained *(excerpt)*; originalfavorites.com GSM-to-oz |
| US labelling | Fibre content, country of origin and company name **or** RN on every garment; origin at the inside centre neck on any garment with a neck, domestic or imported; separate permanent care label. | ftc.gov "Threading your way" guide *(excerpt)*; cpsc.gov Guide to US Apparel and Household Textiles; cbp.gov ICP Marking for Wearing Apparel |
| US duty rates (MFN base) | Cotton knit tees 6109.10.00 = 16.5%; cotton sweatshirts/hoodies 6110.20.20 = 16.5%; cotton knit trousers 6103.42.10 = 16.1%. Extra surcharges may apply by origin. Only relevant if you import directly; US-distributed blanks are already duty-paid. | hts.usitc.gov (primary, not reachable from here); tariffs.wove.com; ustariffrates.com; flexport.com *(excerpts)* |
