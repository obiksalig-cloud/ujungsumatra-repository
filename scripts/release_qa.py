#!/usr/bin/env python3
"""Repository-level release checks for Ujung Sumatra.

This checks tracked documentation and any tracked SVG files. It deliberately
does not claim to validate separately delivered binary artwork archives.
"""
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors, warnings, passed = [], [], []

def require(condition, message):
    (passed if condition else errors).append(message)

def read(path):
    p = ROOT / path
    if not p.is_file():
        errors.append(f"MISSING required file: {path}")
        return ""
    passed.append(f"present: {path}")
    return p.read_text(encoding="utf-8")

brand = read("brand/BRAND_SPEC.md")
art = read("artwork/ARTWORK_REGISTER.md")
ops = read("operations/ROLLOUT_CHECKLIST.md")
qa = read("qa/RELEASE_QA.md")
release = read("release/RELEASE_NOTES_V1.md")

require("WEST SIDES COASTAL" in brand, "brand tagline is exact")
for colour in ("#0B5C63", "#7A8F79", "#E9D9C2", "#9B704B", "#2D2A26"):
    require(colour in brand, f"brand palette includes {colour}")
for product, days in (("Surf Trip", "5 days"), ("Island Trip", "4 days"),
                      ("Jungle Escape", "3 days"), ("Private Journey", "5 days")):
    require(product in brand and days in brand, f"locked portfolio includes {product} / {days}")
for filename in ("SURF_TRIP_RAW_V8_APPROVED.webp", "ISLAND_TRIP_RAW_V8_APPROVED.webp",
                 "JUNGLE_ESCAPE_RAW_V8_APPROVED.webp", "PRIVATE_JOURNEY_RAW_V8_APPROVED.webp"):
    require(filename in art, f"artwork register lists {filename}")
require("2480 × 3508" in brand and "300 DPI" in brand, "A4 print target is documented")
require("1080 × 1350" in brand, "social poster target is documented")
require("Helvetica" in brand, "non-logo typography rule is documented")
require("Tidal Tile" in brand, "Tidal Tile governance is documented")
require("physical merchandise proofs" in brand.lower(), "physical proof gate is documented")
require("separately" in release.lower(), "release distinguishes repository docs from external asset archives")
require("not" in qa.lower() and "binary" in qa.lower(), "QA scope/caveat is documented")

# Asset presence is informational because the release notes explicitly state
# that large binary packages are delivered separately from this Git repository.
assets = list(ROOT.rglob("*.webp")) + list(ROOT.rglob("*.png")) + list(ROOT.rglob("*.jpg")) + list(ROOT.rglob("*.jpeg"))
if assets:
    passed.append(f"found {len(assets)} raster asset(s) in repository")
else:
    warnings.append("no raster artwork binaries tracked; verify the separately delivered master/export ZIP before production")

svgs = list(ROOT.rglob("*.svg"))
for svg in svgs:
    try:
        ET.parse(svg)
        passed.append(f"SVG parses: {svg.relative_to(ROOT)}")
    except ET.ParseError as exc:
        errors.append(f"invalid SVG {svg.relative_to(ROOT)}: {exc}")
if not svgs:
    warnings.append("no SVG files tracked; vector-logo and editable-layout QA remains external")

for item in passed:
    print(f"PASS: {item}")
for item in warnings:
    print(f"WARN: {item}")
for item in errors:
    print(f"FAIL: {item}")
print(f"\nSUMMARY: {len(passed)} passed, {len(warnings)} warnings, {len(errors)} failed")
sys.exit(1 if errors else 0)
