# RELEASE QA — UJUNG SUMATRA V1.2

## Verified local master baseline
- V15 safe-grouped logo pack: 24 SVG variants.
- V15 source QA: 24/24 render-equivalent variants, zero changed pixels.
- Four owner-approved RAW V8 sources remain byte-identical.
- Four poster layouts: SVG, PNG/JPG 1080 × 1350, and A4 PNG/JPG 2480 × 3508 at 300 DPI.
- Local regression test suite: **55/55 passed** on 22 December 2026.
- Local asset manifest: 103 listed files with SHA-256 verification.

## Current object-mark truth
Only Surf Trip RAW V8 contains a visible surfboard. Its derivative carries one small approved V15 emblem. Island Trip, Jungle Escape and Private Journey do not show a surfboard; no artificial board or object mark is permitted. No brand mark is applied to clothing, maps, boats, cups, bags or scenery.

## GitHub CI scope
The repository contains text specifications and documentation tests. The workflow validates brand names, exact tagline, product routes/durations, object-mark rules and stale contradictory instructions. Binary image checks, RAW hash verification, image dimensions, DPI, poster SVG parsing and ZIP integrity are performed in the local V1.2 release runner because the binary assets are delivered separately, not Git-tracked.

## Remaining production gates
- Physical merchandise samples/proofs have not been supplied; production remains gated on proof approval.
- Semantic Illustrator layer reconstruction is incomplete in the V15 source pack.
- Live Instagram/Threads profile updates and publishing remain manual.
- Final commercial itinerary, supplier capacity, prices, inclusions and safety plans must be confirmed before sale.
