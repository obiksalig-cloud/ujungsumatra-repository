# Ujung Sumatra — West Sides Coastal

Repository source of truth for the locked Ujung Sumatra brand identity, artwork register, release governance and QA process.

## Locked identity
- Brand: **UJUNG SUMATRA**
- Tagline: **WEST SIDES COASTAL**
- Master: Ujung Sumatra V15 Primary Mountain Crown, Ocean Teal.
- Non-logo typography: Helvetica family.
- Approved palette and usage constraints: [brand/BRAND_SPEC.md](brand/BRAND_SPEC.md).

Do not redesign, reinterpret or overwrite approved logo geometry or RAW V8 master artwork without explicit owner approval.

## Repository structure
- `brand/` — canonical identity specification.
- `artwork/` — register of approved RAW V8 artwork masters.
- `operations/` — manual rollout checklist and release gates.
- `qa/` — QA baseline, regression criteria and known caveats.
- `release/` — release notes and scope.
- `scripts/release_qa.py` — deterministic documentation and tracked-SVG checks.
- `.github/workflows/brand-release-qa.yml` — GitHub Actions PR/push QA.

## Quality checks
Run locally with Python 3.12 or later:

```bash
python scripts/release_qa.py
```

GitHub Actions runs the same check on pull requests targeting `main`, pushes to `main` and `release/**`, and manual dispatch.

The validator checks required documentation, exact brand rules, portfolio metadata and XML parsing for SVG files present in the repository. It reports missing raster/SVG archives as warnings because approved artwork ZIPs are distributed separately. It does not verify pixel equivalence, physical proofs, live social profiles, route safety, prices, suppliers or commercial readiness.

## Asset custody
The four approved RAW V8 masters and V15 logo/export packages are controlled release assets. Store their immutable originals in the separately managed master archive. Before any production handoff, generate and review a SHA-256 manifest for the actual archive files. Do not invent or infer hashes from filenames or this register.

## Release gates
A passing automated check is not approval to publish or manufacture. Complete [operations/ROLLOUT_CHECKLIST.md](operations/ROLLOUT_CHECKLIST.md), review [qa/RELEASE_QA.md](qa/RELEASE_QA.md), and obtain owner approval for physical proofs and operational/safety gates.

## Contribution policy
- Keep locked master artwork unchanged.
- Make documentation and automation changes in a feature branch and pull request.
- Do not merge automatically while branch divergence, required checks, or owner review are unresolved.
- Record any approved identity revision as a new version with an explicit change log.
