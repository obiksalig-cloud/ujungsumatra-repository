#!/usr/bin/env python3
"""Verify a Ujung Sumatra release ZIP against the V1.2 SHA-256 manifest."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

def verify_archive(archive_path: Path, entries: list[dict]) -> tuple[list[str], list[str]]:
    passed, errors = [], []
    try:
        with zipfile.ZipFile(archive_path, "r") as archive:
            corrupt = archive.testzip()
            if corrupt:
                return passed, [f"ZIP CRC failure: {corrupt}"]
            names = [n for n in archive.namelist() if not n.endswith("/")]
            for entry in entries:
                path = entry["path"].replace("\\", "/").lstrip("/")
                matches = [n for n in names if n == path or n.endswith("/" + path)]
                if len(matches) != 1:
                    errors.append(f"{path}: expected one ZIP member, found {len(matches)}")
                    continue
                name = matches[0]
                info = archive.getinfo(name)
                if info.file_size != entry["bytes"]:
                    errors.append(f"{path}: size {info.file_size}, expected {entry['bytes']}")
                    continue
                digest = hashlib.sha256()
                with archive.open(name) as stream:
                    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                        digest.update(chunk)
                if digest.hexdigest() != entry["sha256"]:
                    errors.append(f"{path}: SHA-256 mismatch")
                else:
                    passed.append(path)
    except (OSError, zipfile.BadZipFile) as exc:
        errors.append(f"cannot read archive: {exc}")
    return passed, errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("--manifest", type=Path, default=Path(__file__).resolve().parents[1] / "qa" / "ASSET_MANIFEST_V1_2.json")
    args = parser.parse_args()
    try:
        entries = json.loads(args.manifest.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"FAIL: cannot read manifest: {exc}")
        return 2
    passed, errors = verify_archive(args.archive, entries)
    for item in errors:
        print(f"FAIL: {item}")
    print(f"SUMMARY: {len(passed)}/{len(entries)} verified; {len(errors)} errors")
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
