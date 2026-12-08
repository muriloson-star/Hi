# Apparel theme — "Apparel — DRAFT (unpublished)"

Shopify theme ID 191198167344, duplicated from the Enerzen draft (191189745968, untouched). **Not published.**

- `src/` — files written to the theme. New: `assets/apparel.css`, `sections/ap-{hero,quote-wall,feature,notes,manifesto}.liquid`. Rewritten: `config/settings_data.json`, `templates/{index,product,collection}.json`, `sections/{header,footer}-group.json`, `layout/theme.liquid` (adds the apparel.css tag).
- `backup-before-apparel/` — the same JSON files as they were before.
- `build_json.py` — regenerates the JSON files in `src/` from the backups (restore backups first; it edits in place).
- `assets/` — logo mark (ink / paper) and favicon, also uploaded to Shopify Files.
- `preview/` — screenshots of the preview render.

Look: paper #F1EEE8 / ink #161615, Cormorant italic lowercase headlines, Jost body, square corners, frame numbers 01/02/03 echoing the photo-strip prints.
Menus created: `apparel-main`, `apparel-footer` (existing menus untouched).
Upload route: files are PUT to a staged upload target and upserted with `themeFilesUpsert` body type URL (async job; check `updatedAt` afterwards — invalid JSON/range values fail silently).
