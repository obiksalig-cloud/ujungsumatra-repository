"""Regression tests for V1.2 manifest integrity and archive verification."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = json.loads((ROOT / "qa/ASSET_MANIFEST_V1_2.json").read_text(encoding="utf-8"))
sys.path.insert(0, str(ROOT / "scripts"))
from verify_asset_archive import verify_archive

def test_manifest_has_103_unique_records():
    assert len(MANIFEST) == 103
    paths = [e["path"] for e in MANIFEST]
    assert len(paths) == len(set(paths))

def test_manifest_sizes_and_hash_syntax():
    assert all(isinstance(e["bytes"], int) and e["bytes"] > 0 for e in MANIFEST)
    assert all(re.fullmatch(r"[0-9a-f]{64}", e["sha256"]) for e in MANIFEST)

def test_four_raw_v8_master_hashes():
    expected = {
        "SURF_TRIP_RAW_V8_APPROVED.webp": "7b877c37c25e4925428c4a40bb0604fc9f7197e2b9ac38414d6b17e61b1bd476",
        "ISLAND_TRIP_RAW_V8_APPROVED.webp": "e3b823528328b473a644c4fed5944896b117e07eef5929d282b50a001b2edfc7",
        "JUNGLE_ESCAPE_RAW_V8_APPROVED.webp": "c0a43cf0e0bf797033ed36223f88ecb7d8683949c146fb0732e93ac0feb61f48",
        "PRIVATE_JOURNEY_RAW_V8_APPROVED.webp": "28addc214d412807114c95f4691bb20f028d3e25614bce913c6a786e088d39bf",
    }
    by_name = {e["path"].split("/")[-1]: e for e in MANIFEST}
    assert all(by_name[name]["sha256"] == digest for name, digest in expected.items())

def test_vector_inventory():
    logos = [e for e in MANIFEST if e["path"].startswith("01_BRAND_MASTER/LOGO_SVG_V15/") and e["path"].endswith(".svg")]
    posters = [e for e in MANIFEST if e["path"].startswith("02_ARTWORK/POSTERS/SVG/")]
    assert len(logos) == 24
    assert len(posters) == 4

def test_archive_verifier_passes_and_rejects_hash(tmp_path):
    payload = b"approved asset"
    z = tmp_path / "test.zip"
    with zipfile.ZipFile(z, "w") as archive:
        archive.writestr("root/assets/logo.bin", payload)
    good = [{"path":"assets/logo.bin","bytes":len(payload),"sha256":hashlib.sha256(payload).hexdigest()}]
    passed, errors = verify_archive(z, good)
    assert len(passed) == 1 and not errors
    bad = [{"path":"assets/logo.bin","bytes":len(payload),"sha256":"0"*64}]
    passed, errors = verify_archive(z, bad)
    assert not passed and any("SHA-256 mismatch" in e for e in errors)

def test_commercial_launch_remains_on_hold():
    gates = (ROOT / "operations/COMMERCIAL_LAUNCH_GATES.md").read_text(encoding="utf-8")
    assert "HOLD" in gates
    assert "No public sale" in gates
