#!/usr/bin/env python3
"""Deterministic repository-level release checks for Ujung Sumatra V1.2."""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors, warnings, passed = [], [], []

def check(condition, message):
    (passed if condition else errors).append(message)

def read(relative_path):
    path = ROOT / relative_path
    if not path.is_file():
        errors.append(f"missing required file: {relative_path}")
        return ""
    passed.append(f"required file exists: {relative_path}")
    return path.read_text(encoding="utf-8")

readme = read("README.md")
brand = read("brand/BRAND_SPEC.md")
artwork = read("artwork/ARTWORK_REGISTER.md")
operations = read("operations/ROLLOUT_CHECKLIST.md")
qa = read("qa/RELEASE_QA.md")
release = read("release/RELEASE_NOTES_V1.md")
read("qa/test_brand_lock.py")
read(".github/workflows/brand-lock-tests.yml")

check("UJUNG SUMATRA" in readme and "WEST SIDES COASTAL" in readme,
      "README has the exact locked brand and tagline")
check("V15 Primary Mountain Crown" in brand and "Ocean Teal" in brand,
      "V1.2 official logo master is documented")
for token in ("#0B5C63", "#7A8F79", "#E9D9C2", "#9B704B", "#2D2A26"):
    check(token in brand, f"palette token present: {token}")
for product, duration, route_tokens in (
    ("Surf Trip", "5 days", ("Lampuuk", "Lhoknga", "Aceh Jaya")),
    ("Island Trip", "4 days", ("Pulau Weh",)),
    ("Jungle Escape", "3 days", ("Aceh Besar", "River & Waterfall")),
    ("Private Journey", "5 days", ("Custom route in Aceh",)),
):
    check(product in brand and duration in brand and all(t in brand for t in route_tokens),
          f"locked product route and duration: {product}")
for filename in ("SURF_TRIP_RAW_V8_APPROVED.webp", "ISLAND_TRIP_RAW_V8_APPROVED.webp",
                 "JUNGLE_ESCAPE_RAW_V8_APPROVED.webp", "PRIVATE_JOURNEY_RAW_V8_APPROVED.webp"):
    check(filename in artwork, f"artwork register contains {filename}")
check("**Surf Trip only:**" in brand, "Surf Trip is the only scene with a surfboard")
check("no surfboard appears" in brand.lower(), "other three scenes explicitly prohibit surfboards")
check("do not emboss" in brand.lower(), "no-logo-on-clothing rule is documented")
check("1080 × 1350" in brand and "2480 × 3508" in brand and "300 DPI" in brand,
      "social and A4 production targets are documented")
check("physical merchandise" in operations.lower() and "safety" in operations.lower(),
      "physical proof and operational safety gates are documented")
check("separately" in release.lower() and "binary" in release.lower(),
      "release notes distinguish repository source from external binary assets")
check("not" in qa.lower() and "physical" in qa.lower(),
      "release QA documents limitations and production gates")

# Binary artwork archives are intentionally external to this documentation repo.
raster = [p for ext in ("*.webp", "*.png", "*.jpg", "*.jpeg") for p in ROOT.rglob(ext)]
if raster:
    passed.append(f"tracked raster files found: {len(raster)}")
else:
    warnings.append("no raster artwork binaries tracked; verify the separate V15/RAW V8 release archive")

svgs = list(ROOT.rglob("*.svg"))
if not svgs:
    warnings.append("no SVG files tracked; vector-logo and poster layout checks remain in the external asset QA")
for svg in svgs:
    try:
        ET.parse(svg)
        passed.append(f"SVG XML valid: {svg.relative_to(ROOT)}")
    except ET.ParseError as exc:
        errors.append(f"invalid SVG {svg.relative_to(ROOT)}: {exc}")

for message in passed:
    print(f"PASS: {message}")
for message in warnings:
    print(f"WARN: {message}")
for message in errors:
    print(f"FAIL: {message}")
print(f"\nSUMMARY: {len(passed)} passed, {len(warnings)} warnings, {len(errors)} failed")
sys.exit(1 if errors else 0)
