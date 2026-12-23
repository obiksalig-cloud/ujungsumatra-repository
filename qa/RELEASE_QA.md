# RELEASE QA — UJUNG SUMATRA V1.2

## External master-package QA (22 December 2026)
The supplied local V1.2 handoff report records:
- **55/55 checks passed; 0 failed.**
- 103 manifest entries; no reported file-size or SHA-256 mismatches.
- Four RAW V8 master WebP files matched owner-supplied originals.
- 24 V15 safe-grouped SVG variants parsed.
- Four poster families each had PNG/JPG social exports, SVG layouts and A4 PNG/JPG exports.
- A4 exports were 2480 × 3508 px with 300 DPI metadata.
- Analytics workbook had no formula errors; the 30-day calendar spans 23 December 2026–21 January 2027.

Complete supplied report: [EXTERNAL_QA_REPORT_V1_2.md](EXTERNAL_QA_REPORT_V1_2.md). These are reported results from the local V1.2 release runner, not a fresh execution against binary archives in GitHub CI.

## Manifest and automated verification
- Canonical 103-entry manifest: [ASSET_MANIFEST_V1_2.json](ASSET_MANIFEST_V1_2.json).
- GitHub CI validates manifest structure, unique paths, byte sizes, SHA-256 syntax and locked master hashes.
- Run `scripts/verify_asset_archive.py` against the separate ZIP to recompute CRC, sizes and SHA-256.

## Remaining production gates
Physical merchandise proofs, semantic Illustrator layer reconstruction, live social publishing, supplier quotes, itinerary, availability, price/inclusions, cancellation terms and safety plans remain outstanding. See [COMMERCIAL_LAUNCH_GATES.md](../operations/COMMERCIAL_LAUNCH_GATES.md). Documentation/CI PASS is not commercial approval.
