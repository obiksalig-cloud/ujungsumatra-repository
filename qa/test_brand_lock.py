"""Documentation-only regression tests for the Ujung Sumatra V1.2 Git repository."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

def test_locked_brand_name_and_tagline():
    readme = read("README.md")
    assert "UJUNG SUMATRA" in readme
    assert "WEST SIDES COASTAL" in readme

def test_locked_trip_durations_and_routes():
    spec = read("brand/BRAND_SPEC.md")
    expected = {
        "Surf Trip": ("5 days", "Lampuuk", "Lhoknga", "Aceh Jaya"),
        "Island Trip": ("4 days", "Pulau Weh"),
        "Jungle Escape": ("3 days", "Aceh Besar", "River & Waterfall"),
        "Private Journey": ("5 days", "Custom route in Aceh"),
    }
    for product, tokens in expected.items():
        assert product in spec
        for token in tokens:
            assert token in spec

def test_only_surf_trip_has_surfboard():
    spec = read("brand/BRAND_SPEC.md")
    artwork = read("artwork/ARTWORK_REGISTER.md")
    assert "**Surf Trip only:**" in spec
    assert "Only Surf Trip RAW V8 contains a visible surfboard" in artwork
    assert "no surfboard appears" in spec.lower()
    assert "do not invent a board" in artwork.lower()

def test_no_fabric_branding():
    spec = read("brand/BRAND_SPEC.md").lower()
    artwork = read("artwork/ARTWORK_REGISTER.md").lower()
    assert "do not emboss" in spec
    assert "no logo emboss" in artwork
    assert "sarung" in spec and "peci" in spec
    assert "sarung" in artwork and "peci" in artwork

def test_raw_v8_immutable_policy():
    artwork = read("artwork/ARTWORK_REGISTER.md")
    assert "immutable" in artwork.lower()
    assert "byte" in artwork.lower()

def test_no_legacy_brand_name_in_active_docs():
    for path in ("README.md", "brand/BRAND_SPEC.md", "artwork/ARTWORK_REGISTER.md",
                 "operations/ROLLOUT_CHECKLIST.md", "qa/RELEASE_QA.md"):
        assert not re.search(r"\bAceh\s+Bagus\b", read(path), re.I)

def test_no_stale_object_mark_claims():
    artwork = read("artwork/ARTWORK_REGISTER.md").lower()
    assert "island trip" in artwork and "no surfboard" in artwork
    assert "private journey" in artwork and "no surfboard" in artwork
    assert "jungle escape" in artwork and "no surfboard" in artwork
