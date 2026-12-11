"""Verify TRC processed dataset v1.0.0 archive or extracted directory."""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import zipfile
from pathlib import Path
import numpy as np

EXPECTED_ZIP_SHA256 = "2c535b0c060848d2c2a5baaf41e7d44330ca3cd92b439c93308516b495a175e0"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_npz(buf: bytes, block: str, split: str, prep_meta: dict) -> None:
    with np.load(io.BytesIO(buf), allow_pickle=False) as z:
        values = z["values"]
        anchors = z["anchors"]
        segments = z["segments"]
        timestamps = z["timestamps"]
        expected = prep_meta["folds"][block][split]
        assert values.shape == (expected["rows"], 17), f"{block}/{split} shape {values.shape}"
        assert len(anchors) == expected["windows"], f"{block}/{split} windows {len(anchors)}"
        assert len(np.unique(segments)) == expected["segments"], f"{block}/{split} segments"
        assert timestamps.dtype == np.int64, f"{block}/{split} timestamp dtype {timestamps.dtype}"


def verify_zip(zip_path: Path) -> None:
    raw = zip_path.read_bytes()
    zip_sha = sha256_bytes(raw)
    assert zip_sha == EXPECTED_ZIP_SHA256, (
        f"Zip SHA-256 mismatch: got {zip_sha}, expected {EXPECTED_ZIP_SHA256}"
    )
    with zipfile.ZipFile(io.BytesIO(raw)) as zf:
        prep = json.loads(zf.read("prepared_data_manifest.json").decode("utf-8"))
        for block in ("block1", "block2", "block3"):
            manifest = json.loads(zf.read(f"{block}/manifest.json").decode("utf-8"))
            for name, expected_sha in manifest.items():
                member_bytes = zf.read(f"{block}/{name}")
                actual_sha = sha256_bytes(member_bytes)
                assert actual_sha == expected_sha, f"{block}/{name}: {actual_sha} != {expected_sha}"
                if name.endswith(".npz"):
                    split = name[:-4]
                    check_npz(member_bytes, block, split, prep)
    print(f"PASS: verified zip {zip_path} (SHA-256 {zip_sha}) and all 9 NPZ splits.")


def verify_dir(data_dir: Path) -> None:
    prep_path = data_dir / "prepared_data_manifest.json"
    if not prep_path.exists():
        prep_path = Path(__file__).with_name("prepared_data_manifest.json")
    prep = json.loads(prep_path.read_text(encoding="utf-8"))
    for block in ("block1", "block2", "block3"):
        manifest = json.loads((data_dir / block / "manifest.json").read_text(encoding="utf-8"))
        for name, expected_sha in manifest.items():
            target = data_dir / block / name
            raw = target.read_bytes()
            actual_sha = sha256_bytes(raw)
            assert actual_sha == expected_sha, f"{target}: {actual_sha} != {expected_sha}"
            if name.endswith(".npz"):
                check_npz(raw, block, name[:-4], prep)
    print(f"PASS: verified extracted directory {data_dir} and all 9 NPZ splits.")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--zip", type=Path, help="Path to TRC_Processed_Data_v1.0.0.zip")
    g.add_argument("--dir", type=Path, help="Path to extracted dataset directory")
    args = ap.parse_args()
    if args.zip is not None:
        verify_zip(args.zip)
    else:
        verify_dir(args.dir)


if __name__ == "__main__":
    main()
