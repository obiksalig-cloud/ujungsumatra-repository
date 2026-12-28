"""Documentation-only regression tests for the locked Ujung Sumatra V1.2 identity."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

def test_locked_brand_name_and_tagline():
    readme = read("README.md")
    assert "UJUNG SUMATRA" in readme
    assert "WEST SIDES COASTAL" in readme

def test_current_master_logo_reference_and_palette():
    spec = read("brand/BRAND_SPEC.md")
    assert "LOCKED BRAND SPECIFICATION V1.2" in spec
    assert "V15 Primary Mountain Crown, Ocean Teal" in spec
    assert "UJUNG_SUMATRA_PRIMARY_MOUNTAIN_CROWN__OCEAN_TEAL__SAFE_LAYERED_V15.svg" in spec
    expected = {
        "Ocean Teal": "#0B5C63",
        "Coastal Sage": "#7A8F79",
        "Sand Beige": "#E9D9C2",
        "Earth Brown": "#9B704B",
        "Charcoal": "#2D2A26",
    }
    for role, colour in expected.items():
        assert re.search(rf"(?mi)^\s*-\s*{re.escape(role)}:\s*{re.escape(colour)}\s*$", spec)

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
    assert "one visible hard surfboard" in artwork
    assert "no surfboard appears" in spec.lower()
    assert "do not invent a board" in spec.lower()

def test_no_fabric_branding():
    spec = read("brand/BRAND_SPEC.md").lower()
    artwork = read("artwork/ARTWORK_REGISTER.md").lower()
    assert "do not emboss" in spec
    assert "no logo emboss" in artwork
    assert "sarung" in spec and "peci" in spec
    assert "sarung" in artwork and "peci" in artwork

def test_raw_v8_immutable_policy_and_source_inventory():
    artwork = read("artwork/ARTWORK_REGISTER.md")
    lower = artwork.lower()
    assert "keep raw v8 masters immutable" in lower
    assert "never overwrite or re-encode the source master" in lower
    for source in [
        "SURF_TRIP_RAW_V8_APPROVED.webp",
        "ISLAND_TRIP_RAW_V8_APPROVED.webp",
        "JUNGLE_ESCAPE_RAW_V8_APPROVED.webp",
        "PRIVATE_JOURNEY_RAW_V8_APPROVED.webp",
    ]:
        assert source in artwork

def test_no_legacy_brand_name_in_active_docs():
    for path in ("README.md", "brand/BRAND_SPEC.md", "artwork/ARTWORK_REGISTER.md",
                 "operations/ROLLOUT_CHECKLIST.md", "qa/RELEASE_QA.md"):
        assert not re.search(r"\bAceh\s+Bagus\b", read(path), re.I)

def test_no_stale_object_mark_claims():
    artwork = read("artwork/ARTWORK_REGISTER.md").lower()
    assert "island trip" in artwork and "no surfboard" in artwork
    assert "private journey" in artwork and "no surfboard" in artwork
    assert "jungle escape" in artwork and "no surfboard" in artwork

def test_v4_usage_policy_is_read_only_and_does_not_change_identity():
    policy = read("01_OWNER_CONTROL/BRAND_ASSET_CUSTODY_V4.md").lower()
    assert "read-only" in policy
    assert "never edit it in place" in policy
    assert "v15 primary mountain crown" in policy
    assert "raw v8" in policy

def test_private_journey_three_subject_lock_is_preserved():
    policy = read("01_OWNER_CONTROL/BRAND_ASSET_CUSTODY_V4.md").lower()
    for token in ["one male traveller", "one female traveller", "one local host", "do not add/remove/reinterpret people"]:
        assert token in policy
