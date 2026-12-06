# Enerzen: brand identity

*v2, 2026-12-06. Replaces the "Alder & Rain" draft (v1). The product is a filtered handheld shower head with replacement cartridges.*

## 1. Name

**Enerzen**

- **Meaning.** *Energy* and *zen*: the morning shower that wakes you and the evening one that settles you. Two moods, one daily ritual.
- **Why it replaces "Alder & Rain".** The store is already called Enerzen and already owns **enerzen.us**. Keeping the name avoids a store rename, a second Shopify plan and a new domain. A single invented word also reads cleaner in a luxury wordmark than a two-word ampersand name.
- **The old name is retired.** No "Alder & Rain" text remains on the draft theme, products, pages or shipping profiles.
- **Trademark.** Not yet searched. **Before launch:** run a USPTO knock-out search for "Enerzen" in class 11 (shower heads, water filters) and class 21. The store previously sold an "EnerZen Herbal Diffuser"; check whether that seller registered anything. Filing costs money, so it needs owner approval.

## 2. Positioning

- **Category:** a quiet-luxury filtered shower head with fair refills, for the US.
- **For:** renters and homeowners aged 24–45 in chlorinated or hard-water cities who care how their bathroom looks and how their day starts. They distrust wellness hype and have already seen $150 filters on TikTok.
- **Against:** "miracle" beauty filters at $129–169 with heavy claims, and $24–37 anonymous marketplace heads with no data.
- **Positioning statement:** *For people who treat the shower as a daily ritual, Enerzen is the filtered shower head made to be seen: a four-stage cartridge visible through the handle, every specification stated, and refills priced with restraint.*

### Promise

> **The filtered shower, considered.**

Three proof points. Each is factual and checkable, and none is a health claim:

1. **Made to be seen.** The cartridge sits behind a window in the handle. Every stage is named, and flow rate and thread size are on the page. Filtration figures appear only after an accredited lab report on our exact cartridge.
2. **Refills priced with restraint.** $29, or $22.25 each in a 4-pack. No subscription is needed for the best price.
3. **In place within a minute.** Hand-tight, with thread tape in the box. No tools or landlord needed for most showers.

## 3. Brand story

> Filtered shower heads have become one of the most common bathroom upgrades, and most are sold on promises nobody can check.
>
> We believe the shower should be treated as a daily ritual, and the object at its centre made with care and sold with honesty. So Enerzen arrives with the specification up front: what is inside the cartridge, in what order, the flow rate it is built to, the thread it fits, and what a year of refills costs.
>
> The name joins *energy* and *zen*: the morning and the evening of the same ritual.

*The About page (`store/pages/about.html`) carries the long version. Replace it with the founder's real story when available.*

## 4. Target audience

| Persona | Who | Trigger | What they need to hear |
|---|---|---|---|
| **The Renter Upgrader** (primary) | 24–34, apartment in a big city, design-conscious, TikTok and Instagram native | Saw a "used vs new filter" video; moved somewhere new; the shower feels off | A 60-second install, no landlord needed, looks good, takes it when they move |
| **The Routine Investor** | 28–45, spends on skincare and haircare, reads ingredient lists | Researching hard water and chlorine; wants an upgrade without hype | Specs, the cartridge stages, fair refill cost, no pseudo-science |
| **The Homeowner Fixer** | 35–55, owns a home, practical | An existing filter is ugly, leaks or costs a lot to refill | Finish quality, solid build, a real return policy, refills without a subscription |
| **The Gifter** | Any age, buying for a new homeowner or partner | Housewarming, Valentine's Day, Mother's Day | A beautiful box, a useful gift that isn't a gimmick, easy returns |

## 5. Visual identity

**Design thesis:** *Quiet luxury, honest detail.* An ivory and onyx palette, a high-contrast editorial serif, small tracked capitals, generous space and hairline rules. The spec sheet stays visible; it is presented the way a watch brand presents a calibre.

### Logo

- **Wordmark:** "ENERZEN" in Cormorant Garamond capitals, widely tracked. Files: `logo/enerzen-wordmark-ink.png` (on light) and `logo/enerzen-wordmark-ivory.png` (on dark).
- **Monogram:** an ivory "E" inside a fine champagne ring on an onyx square, used for the favicon and social avatar (`logo/enerzen-monogram.png`).
- These were generated in code (`tools/renders/logo.js`) from open-licence fonts. Have a designer refine them before printing packaging.

### Colour palette

| Name | Hex | Token | Role |
|---|---|---|---|
| Onyx | `#141413` | `--ar-ink` | Text, primary buttons, dark sections |
| Ivory | `#F6F3EE` | `--ar-paper` | Main background |
| Bone | `#ECE7DF` | `--ar-mist` | Alternate sections, image grounds |
| Stone | `#D6CEC2` | `--ar-stone` | Rules and quiet fills |
| Champagne | `#A88B5C` | `--ar-copper` | Accent: small labels, numerals, hairline details. Never body text. |
| Pale champagne | `#C9B48C` | `--ar-rain` | Accent on dark sections |

- Theme colour schemes:
  - scheme-1: Ivory
  - scheme-2: Bone
  - scheme-3: Onyx
  - scheme-4: Ivory with a Champagne button
  - scheme-5: Deep onyx `#1E1D1B`
- The cartridge colours in the renders and the layer diagram (sage, copper, pale blue, ivory) represent the four media stages. Match them to the real cartridge once samples arrive.

### Typography

- **Headings:** **Cormorant** (Shopify font library, weight 500). Large sizes, tight leading, italic for a single emphasised word ("refined.").
- **Body/UI:** **Jost** 400/500 at 15–16 px, line height 1.75.
- **Labels:** Jost 500 in capitals at 10–11 px with 0.26–0.32 em tracking. Used for eyebrows, buttons, navigation and spec labels.
- **Spec values** are set in Cormorant, so the data reads as part of the design rather than a monospace afterthought.

### Imagery

- **Now:** studio renderings of the product, made in code with three.js (`tools/renders/`): gunmetal and chalk heads, the Year Kit, the cartridge and 4-pack, a window close-up and a dark hero. Files are in `renders/`. The Terms page says product images are renderings.
- **Before paid ads:** replace them with real photography of the actual sample. Use natural light, stone, linen and steam. Make sure the finish and cartridge colours match the product shipped.
- **Never:** "glowing skin" models, before/after skin or hair photos, sparkle effects, fake lab coats.

### Layout rules

- Square corners everywhere (radius 0). Hairline rules instead of boxes and shadows.
- Section padding of 80–170 px. One idea per section. Sections alternate Ivory, Bone and Onyx.
- Each section opens with an eyebrow: champagne capitals behind a 32 px hairline.
- Buttons are solid onyx (or ivory on dark) or 1 px outline, in tracked capitals.

## 6. Voice

- **Calm, assured, specific.** Short sentences, numbers over superlatives. Luxury comes from restraint, never from claims. Words such as "complimentary", "considered" and "refined" are welcome; "revolutionary" and "miracle" are not.
- **Do:** "Hand-tight in about a minute." "Four stages: screen, carbon, copper-zinc media, calcium sulfite." "Replace it every 60–90 days."
- **Don't:** "Transform your skin!" "Removes 99% of toxins!" "Doctor-recommended." "Miracle." "Detox." Never imply a medical, skin, hair or antimicrobial benefit.
- **Claims policy:**
  - Filtration percentages and NSF/ANSI 177 language may be used *only* after an accredited lab report for our exact cartridge SKU is on file.
  - "KDF" is a trademark: write "copper-zinc (KDF-55-type) media" only if the supplier documents genuine media; otherwise write "copper-zinc media".
