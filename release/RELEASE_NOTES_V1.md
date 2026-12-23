# UJUNG SUMATRA — BRAND ROLLOUT V1.2

**Release date:** 22 December 2026  
**Brand:** UJUNG SUMATRA  
**Tagline:** WEST SIDES COASTAL

## Scope
Name-and-tagline-only rebrand. All previously approved visual identity elements remain locked and unchanged.

## V1.2 hardening
- Corrected source-of-truth logo path to V15 Primary Mountain Crown / Ocean Teal.
- Corrected the scene inventory: only Surf Trip includes a surfboard in RAW V8.
- Restricted the board emblem to the Surf Trip poster derivative.
- Reaffirmed the no-logo-on-fabric rule.
- Synced the 30-day calendar and analytics workbook through 21 January 2027.
- Added documentation regression tests and GitHub Actions workflow.

## Repository QA automation
- Existing V1.2 regression tests are retained and run by GitHub Actions.
- Added `scripts/release_qa.py` to validate required documents, locked identity tokens, product routes/durations, object-mark constraints, export targets and tracked SVG XML.
- The unified workflow runs both test suites on pull requests to `main`, pushes to `main` and `release/**`, and manual dispatch.
- Missing raster/vector archives are reported as warnings because release binaries are delivered separately; the repository workflow does not claim pixel, DPI, SHA-256 or physical-proof verification.

## Binary release contents
The local master ZIP contains V15 logo masters and variants, four RAW V8 masters, four poster SVG/PNG/JPG layouts, A4 300 DPI exports, social kit, playbook, calendar, analytics, previews and QA manifests.

## Repository scope
Git tracks the source-of-truth specifications, artwork register, operations checklist, QA suite, release notes and automation. Binary asset archives are supplied separately; they are not represented as Git-tracked files.

## Release conditions
Live Instagram/Threads profile changes require manual owner execution. Merchandise production requires physical proof approval. Commercial launch requires supplier, itinerary, price and safety gates.
