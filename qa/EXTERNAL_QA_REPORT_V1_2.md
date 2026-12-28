# UJUNG SUMATRA V1.2 — QA REPORT

**Result: 55/55 passed; 0 failed.**

All tests below are run by `run_release_tests.py`.

| Result | Test | Detail |
|---|---|---|
| PASS | Brand name UJUNG SUMATRA present |  |
| PASS | Exact tagline WEST SIDES COASTAL present |  |
| PASS | No old brand name in active documents |  |
| PASS | No stale V6 poster references in active documents |  |
| PASS | No obsolete Gayo destination in active documents |  |
| PASS | Official V15 logo path referenced |  |
| PASS | Product lock: Surf Trip |  |
| PASS | Product lock: Island Trip |  |
| PASS | Product lock: Jungle Escape |  |
| PASS | Product lock: Private Journey |  |
| PASS | Object inventory: only Surf Trip has a board |  |
| PASS | Clothing branding prohibition present |  |
| PASS | RAW V8 immutable hash: SURF_TRIP | 7b877c37c25e4925428c4a40bb0604fc9f7197e2b9ac38414d6b17e61b1bd476 |
| PASS | RAW V8 immutable hash: ISLAND_TRIP | e3b823528328b473a644c4fed5944896b117e07eef5929d282b50a001b2edfc7 |
| PASS | RAW V8 immutable hash: JUNGLE_ESCAPE | c0a43cf0e0bf797033ed36223f88ecb7d8683949c146fb0732e93ac0feb61f48 |
| PASS | RAW V8 immutable hash: PRIVATE_JOURNEY | 28addc214d412807114c95f4691bb20f028d3e25614bce913c6a786e088d39bf |
| PASS | V15 primary PNG present |  |
| PASS | V15 canonical SVG present |  |
| PASS | All 24 V15 SVG variants parse | count=24 errors=[] |
| PASS | Poster PNG 1080x1350: SURF_TRIP |  |
| PASS | Poster JPG 1080x1350: SURF_TRIP |  |
| PASS | Poster SVG valid with embedded raster plate: SURF_TRIP |  |
| PASS | A4 PNG 2480x3508 / 300 DPI: SURF_TRIP | dpi=(299.9994, 299.9994) |
| PASS | A4 JPG 2480x3508 / 300 DPI: SURF_TRIP | dpi=(300, 300) |
| PASS | Poster PNG 1080x1350: ISLAND_TRIP |  |
| PASS | Poster JPG 1080x1350: ISLAND_TRIP |  |
| PASS | Poster SVG valid with embedded raster plate: ISLAND_TRIP |  |
| PASS | A4 PNG 2480x3508 / 300 DPI: ISLAND_TRIP | dpi=(299.9994, 299.9994) |
| PASS | A4 JPG 2480x3508 / 300 DPI: ISLAND_TRIP | dpi=(300, 300) |
| PASS | Poster PNG 1080x1350: JUNGLE_ESCAPE |  |
| PASS | Poster JPG 1080x1350: JUNGLE_ESCAPE |  |
| PASS | Poster SVG valid with embedded raster plate: JUNGLE_ESCAPE |  |
| PASS | A4 PNG 2480x3508 / 300 DPI: JUNGLE_ESCAPE | dpi=(299.9994, 299.9994) |
| PASS | A4 JPG 2480x3508 / 300 DPI: JUNGLE_ESCAPE | dpi=(300, 300) |
| PASS | Poster PNG 1080x1350: PRIVATE_JOURNEY |  |
| PASS | Poster JPG 1080x1350: PRIVATE_JOURNEY |  |
| PASS | Poster SVG valid with embedded raster plate: PRIVATE_JOURNEY |  |
| PASS | A4 PNG 2480x3508 / 300 DPI: PRIVATE_JOURNEY | dpi=(299.9994, 299.9994) |
| PASS | A4 JPG 2480x3508 / 300 DPI: PRIVATE_JOURNEY | dpi=(300, 300) |
| PASS | Tidal Tile SVG parses |  |
| PASS | Surf Trip board-emblem derivative exists |  |
| PASS | RAW Surf Trip master remains separate and unchanged |  |
| PASS | CSV calendar spans a full 30-day window | 2026-12-23 to 2027-01-21 / rows=31 |
| PASS | CSV calendar has no stale V6 poster language |  |
| PASS | Analytics workbook contains no formula errors |  |
| PASS | Workbook calendar has no stale V6 poster language |  |
| PASS | Workbook calendar uses V1.2 current poster language |  |
| PASS | Workbook calendar ends on day 30 (21 Jan 2027) |  |
| PASS | Platform breakdown formulas respect reporting window |  |
| PASS | V1.2 playbook PDF has six pages and current release language | pages=6 |
| PASS | PDF references current Ujung Sumatra and locked trips |  |
| PASS | One authoritative active analytics workbook | ['UJUNG_SUMATRA_IG_THREADS_ANALYTICS_TRACKER.xlsx'] |
| PASS | One authoritative active playbook PDF | ['UJUNG_SUMATRA_BRAND_ROLLOUT_PLAYBOOK.pdf'] |
| PASS | Superseded local files retained only in archive |  |
| PASS | SHA-256 manifest matches all listed files | entries=103 mismatches=[] |

## Manual / external release gates

- The source RAW V8 masters are byte-identical to the owner-supplied files; derivatives do not overwrite them.
- The Surf Trip surfboard emblem was reviewed visually on the poster derivative. No marks were added to clothing, boats, route maps, cups, bags or scenery.
- Physical merchandise samples/proofs are not available in this package; production remains gated on vendor proof approval.
- Instagram and Threads profile edits and publishing have not been performed from this workspace.
- Supplier quotes, detailed itineraries, availability, prices and safety plans require operational confirmation before commercial sale.
- Binary archives are delivered as local ZIP handoff files; they are not Git-tracked in the current repository.
