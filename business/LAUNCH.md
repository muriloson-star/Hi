# Enerzen — QA report, launch checklist and approvals

Status on 2026-12-06: **built, nothing live.** The live storefront (the old diffuser theme) is unchanged.

- **Theme:** "Enerzen — DRAFT (unpublished)", id 190871208240. Preview: `https://enerzen.us/?preview_theme_id=190871208240`. The preview only shows the products and pages while they are Active/Unlisted and published.
- **Products:** both in **Draft**.
- **Pages:** all 7 **unpublished**.

## 1. QA results (Phase 9)

QA ran on the preview link, first on 2026-12-05 and again after the Enerzen redesign on 2026-12-06. Products and pages were temporarily set to Unlisted/Published for the tests, then reverted. Re-run with `node tools/qa.js`.

| Check | Result | Notes |
|---|---|---|
| All 11 paths return 200 (home, 2 products, 7 pages, cart) | Pass | Desktop 1440 px and mobile 390 px |
| Liquid errors | Pass | None |
| Horizontal overflow on mobile | Pass | The comparison table scrolls inside its own box, by design |
| Broken images | Pass | 0 after scrolling to load lazy images |
| Old brand name ("Alder") anywhere in page text | Pass | 0. Tab titles read "… – Enerzen" (store name), which now matches the brand |
| Variant picker (finish × set; single/2/4-pack) | Pass | Prices $89 / $149 / $29 / $52 / $89 |
| Add to cart → cart | Pass | 2026-12-06: Year Kit selected, cart drawer shows "Gunmetal / Year Kit, $149.00" |
| Products showed **Sold out** | **Fixed** | The General shipping profile has no fulfilment location. Our 7 variants moved to two dedicated shipping profiles ("Enerzen — shower heads (US excl. CA, WA)", "Enerzen — cartridges (all US)"). |
| Shipping rates (draft-order calculation, no order created) | Pass | Head to NY: free. Year Kit to HI: free. Cartridge to CA: free. **Head to CA: no rate (blocked, as intended).** |
| Checkout page | Not reachable from the test sandbox | Shopify redirects to shop.app, which the sandbox blocks. **Owner: run one test order in Shopify's test mode before launch.** |
| Visual bugs | Fixed | Layer-diagram colours match the cartridge renders. Hairlines visible on dark sections. Mobile header menu icon back in the header row. Mobile hero shows the product. Footer links and signup legible. |
| Claims audit | Fixed | Removed "when the chlorine smell comes back" (implied an untested result) from 4 templates and the cartridge description. No filtration %, health, skin/hair or bacteria claims anywhere. |
| Fake urgency, fake reviews, countdowns, sales pop-ups | None | The reviews section shows an honest empty state |
| Policies | Written, with placeholders | Shipping, returns, privacy, terms; placeholders listed below |
| Payments | Uses the store's existing Shopify Payments | Payment icons render from the store's enabled methods |

**Known cosmetic items (not blockers):**
- The install-step tiles show large numerals instead of photos. Swap in real install photos when you have samples.
- **Placeholder photos (2026-12-07):** the shower head gallery, homepage hero, story and specs images, and the About image are free Pexels stock photos (Kaboompics; Pexels licence, commercial use allowed). They show a generic chrome handheld, **not the Enerzen product** (no cartridge window, wrong finishes). **Launch blocker:** replace them with photos of the real product before the store goes live, or customers would be misled. Swap list: `tools/gen_templates.py` (`PH(...)`) and the head product's media. Cartridge images are still the 3D renders (`brand/renders/`), labelled as renderings in the Terms.
- The purple Shop Pay button and installment note come from Shopify. They clash slightly with the palette but help conversion, so I left them on. To hide them: product template → Buy buttons → uncheck "Show dynamic checkout buttons".

## 2. Launch checklist (in order)

1. ☐ **Order samples**: approved 2026-12-07 (≈ $230–330). You place the order: messages, links and photo shot list in `research/05-sample-order.md`.
2. ☐ On every sample, test flow at 60/80 psi (must be ≤ 1.8 gpm), fit on a US 1/2" arm, leaks, plating, hose pull and cartridge swap.
3. ☐ **Confirm box contents** match the site: 59" hose, holder, thread tape, spare washer. Edit the Specifications tab if anything differs.
4. ☐ Pick a supplier, then send the RFQ (flow rate, thread, finish, packed weight, test reports).
5. ☐ Send the cartridge to an accredited lab (free chlorine, NSF/ANSI 177 method). Publish the report when it arrives; until then, no filtration numbers.
6. ☐ CA (MAEDbS) and WA appliance listings. Until then, keep the head shipping profile excluding CA and WA.
7. ☐ USPTO knock-out search for "Enerzen" (classes 11 and 21). The domain enerzen.us is already owned.
8. ☐ Fill the policy placeholders: [Legal business name], [Business address], [support email], [State], [date of launch].
9. ☐ Set up the support inbox and a reviews app that shows **verified buyers only**.
10. ☐ **Blocker:** photograph the real product; replace the stock placeholder photos and the renderings.
11. ☐ Retire the old diffuser product: archive it or keep it off the new theme. The new theme does not link to it.
12. ☐ Place a **test order** in Shopify test mode and check emails, taxes and the shipping rate.
13. ☐ Set products to Active, publish the 7 pages, and **publish the theme** (connector blocks theme publishing, so do it in Shopify admin: Online Store → Themes → Publish).
14. ☐ Start organic TikTok per `marketing/MARKETING.md` week 1. Paid ads only after the go/no-go gate.

## 3. Needs your approval

| # | Decision | Cost / risk | My recommendation |
|---|---|---|---|
| 1 | ~~Store identity~~ **Resolved 2026-12-06: the brand is Enerzen**, the existing store name | No rename, no new store | Done. Still decide what happens to the diffuser product (checklist 11) |
| 2 | **Order samples** | ≈ $230–330 | **Approved 2026-12-07**; you place the order |
| 3 | **Lab test** | ≈ $1,500–4,000 (get quotes) | Yes, before any filtration claim |
| 4 | **Dropship test vs. private label** | Dropship: no inventory but break-even CPA $37.67. Private label: ≈ $14.5–21.8k upfront | Organic-only dropship test first; private label once ≥ 20 organic orders |
| 5 | ~~Domain purchase~~ Not needed: enerzen.us is already owned | $0 | Optionally buy enerzen.com, if available, after the USPTO search |
| 6 | **Publish the theme** and activate products/pages | Replaces the live Enerzen storefront | Only after items 1–3 |
| 7 | **Creator seeding** | 10 units ≈ $240–590 | Week 2 after launch |
| 8 | **Paid ads test** | $600 Meta + $300 TikTok Spark | Only after the organic gate in `marketing/MARKETING.md` §7 |
| 9 | **Reviews app** | ≈ $0–15/mo | Yes, verified buyers only |
| 10 | Optional refill subscription app | ≈ $0–20/mo | Later; the site promises refills never require one |
| 11 | **Founder story** on About page | Free | Replace the placeholder story with your real one |
| 12 | Reconnect the Shopify connector's theme tools (theme_bash, theme_screenshot) | Free | Optional; speeds up future edits |

## 4. Shopify changes made (all reversible)

| What | ID / name | State now |
|---|---|---|
| Theme | "Enerzen — DRAFT (unpublished)" 190871208240 | Unpublished |
| Product: The Filtered Shower Head (4 variants) | 15482012827952 | Draft |
| Product: Replacement Cartridge (3 variants) | 15482014564656 | Draft |
| Pages ×7 (`our-story`, `questions`, `get-in-touch`, `shipping`, `returns`, `privacy`, `terms`) | 164941889840 … 164942086448 | Unpublished |
| Menus | ar-main, ar-footer-shop, ar-footer-help, ar-footer-legal | Used only by the draft theme |
| Shipping profiles | "Enerzen — shower heads (US excl. CA, WA)", "Enerzen — cartridges (all US)" | Free standard rate, affect only our 7 variants |
| Files | Enerzen wordmarks (ink, ivory), monogram, 7 product renderings | In Shopify Files |

Both products are still attached to the Online Store channel, but Draft status keeps them off the storefront. The connector blocks unpublishing.
