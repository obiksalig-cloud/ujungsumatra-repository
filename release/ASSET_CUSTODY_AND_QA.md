# V1.2 ASSET CUSTODY & QA EVIDENCE

**Evidence package date:** 22 December 2026  
**Brand:** UJUNG SUMATRA — WEST SIDES COASTAL

## Handoff artifacts recorded in Library
| Artifact | Recorded size | Purpose |
|---|---:|---|
| `UJUNG_SUMATRA_MASTER_BRAND_ROLLOUT_V1_2.zip` | 74,193,104 bytes | Master rollout package |
| `UJUNG_SUMATRA_ARTWORK_EXPORTS_V1_2.zip` | 67,442,516 bytes | Artwork export package |
| `ASSET_MANIFEST_V1_2.json` | 19,683 bytes | 103-file byte-size/SHA-256 inventory |
| `QA_REPORT_V1_2.md` | 4,532 bytes | 55-check external QA report |

The supplied QA report states 55/55 passed, zero failed, and all 103 manifest records matched the packaged files. This repository imports that report and manifest as owner-supplied evidence.

The Library ZIPs could not be materialized as raw bytes during this repository update. Therefore archive CRC and SHA-256 have **not** been independently rerun in this GitHub session. Do not describe the supplied report as a new verification.

## Reproducible verification
Run:
```bash
python scripts/verify_asset_archive.py /path/to/UJUNG_SUMATRA_MASTER_BRAND_ROLLOUT_V1_2.zip
```
The verifier checks ZIP CRC, exact uncompressed member size and SHA-256 for every manifest entry. It supports a single enclosing root folder, does not modify the archive, and exits non-zero for missing/ambiguous members, CRC errors, size mismatches or hash mismatches.

## Custody rules
1. Keep V15 logo masters and four RAW V8 WebP masters immutable.
2. Treat poster SVG/PNG/JPG and print exports as derivatives.
3. Surf Trip board emblem exists only on the Surf Trip derivative; RAW master remains unchanged.
4. Private Journey composition remains male traveler + female traveler + local host.
5. No fabric branding or forced object marks on maps, boats, cups, bags or scenery.
6. Store new approved versions as new releases; never overwrite locked source in place.
