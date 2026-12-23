# UJUNG SUMATRA
## WEST SIDES COASTAL

Source-controlled specification and QA home for the approved Ujung Sumatra brand system.

## Locked identity
This is a name-and-tagline-only rebrand:
- Brand: **UJUNG SUMATRA**
- Tagline: **WEST SIDES COASTAL**

All approved V15 visual identity elements remain locked: master logo geometry and custom lettering, palette, Helvetica family for non-logo typography, layout, raw linocut/screen-print artwork language, Tidal Tile motif, object-mark rules and product architecture.

## Locked products
| Product | Duration | Route / focus |
|---|---:|---|
| Surf Trip | 5 days | Lampuuk · Lhoknga · Aceh Jaya |
| Island Trip | 4 days | Pulau Weh |
| Jungle Escape | 3 days | Aceh Besar · River & Waterfall |
| Private Journey | 5 days | Custom route in Aceh |

## Master assets
- Official logo master: V15 Primary Mountain Crown / Ocean Teal.
- Official local vector path: `01_BRAND_MASTER/LOGO_SVG_V15/UJUNG_SUMATRA_PRIMARY_MOUNTAIN_CROWN__OCEAN_TEAL__SAFE_LAYERED_V15.svg`.
- Official local transparent PNG: `01_BRAND_MASTER/LOGO_PNG/UJUNG_SUMATRA_PRIMARY_MOUNTAIN_CROWN_OCEAN_TEAL_1600.png`.
- Four owner-approved RAW V8 scene masters remain immutable.
- Helvetica family applies to all non-logo text; the logo lettering is not converted.

## Object-mark rules
Only Surf Trip RAW V8 contains a visible surfboard. A single small V15 emblem is applied to a separate Surf Trip poster derivative only. Island Trip, Jungle Escape and Private Journey do not contain a surfboard; do not invent boards or add unrelated object marks. No logos are embossed, printed or embroidered on clothing.

## Repository structure
- `brand/` — source-of-truth brand rules.
- `artwork/` — immutable RAW V8 register and export requirements.
- `operations/` — rollout checklist.
- `qa/` — regression suite and release checks.
- `release/` — versioned release notes.
- `scripts/release_qa.py` — deterministic repository documentation and tracked-SVG validation.
- `.github/workflows/brand-lock-tests.yml` — unified CI workflow for regression tests and release QA.

## Quality checks
Run locally with Python 3.12 or later:

```bash
python -m pip install pytest
python -m pytest -q qa/test_brand_lock.py
python scripts/release_qa.py
```

GitHub Actions runs both checks on pull requests targeting `main` and pushes to `main` or `release/**`. The workflow can also be started manually.

The release validator checks required documentation, exact locked brand tokens, product routes and durations, scene/object-mark rules, export dimensions and XML parsing for SVG files tracked in Git. Missing binary artwork is reported as a warning because the approved V15/RAW V8 archives are distributed separately. This repository CI does not claim pixel-equivalence, binary hash, image-DPI, physical-proof, live-social, route-safety or commercial-readiness validation.

## Asset custody
The four approved RAW V8 masters and V15 logo/export packages are controlled release assets. Store their immutable originals in the separately managed master archive. Before any production handoff, generate and review a SHA-256 manifest for the actual archive files. Do not invent or infer hashes from filenames or this register.

## Release gates
A passing automated check is not approval to publish or manufacture. Complete [operations/ROLLOUT_CHECKLIST.md](operations/ROLLOUT_CHECKLIST.md), review [qa/RELEASE_QA.md](qa/RELEASE_QA.md), and obtain owner approval for physical proofs and operational/safety gates.

## Contribution policy
- Keep locked master artwork unchanged.
- Make documentation and automation changes in a feature branch and pull request.
- Do not merge automatically while required checks or owner review are unresolved.
- Record any approved identity revision as a new version with an explicit change log.
