# Production: turning the designs into real garments

| File | What it is |
|---|---|
| `00-design-review.md` | Phase 1: every design analysed, production risks, what's needed, your decisions, sources for the rules used |
| `quote-series/techpack/01-spec-sheet.md` | Phase 2: spec sheet and tech pack (fit, POM, fabric, colour, print, labels, tests, QC, approval gates) |
| `quote-series/techpack/flats/` | Technical flats, front and back, to scale |
| `quote-series/separations/` | Film-ready halftone separations and proofs (fog mountains, night roses) |
| `quote-series/02-sourcing-and-costing.md` | Phases 3 and 6: blank and printer shortlist, budget under $1,000, pricing, small vs larger run |
| `quote-series/03-sample-plan.md` | Phase 4: sample steps, approval checklists, draft quote request (not sent) |
| `quote-series/sources/` | Raw sourcing research (reported, unconfirmed) |
| `brand/` | Phase 5: neck labels, hang tag, sticker, insert card, packaging, photography direction |

Regenerate: `python3 tools/separate.py <design>`, `python3 tools/techflats.py`, `python3 tools/brandkit.py`, then `node tools/render_svgs.js <dir>`.
