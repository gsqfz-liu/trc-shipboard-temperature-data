"""Optional compressed CSV export from extracted v1.0.0 NPZ files; NPZ remains authoritative."""
from __future__ import annotations

import argparse
import csv
import gzip
import json
from pathlib import Path
import numpy as np


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data-dir", type=Path, default=Path("."), help="Extracted TRC dataset directory")
    ap.add_argument("--out-dir", type=Path, default=Path("csv_export"), help="Output directory")
    args = ap.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    for block in ("block1", "block2", "block3"):
        names = json.loads((args.data_dir / block / "normalizer.json").read_text(encoding="utf-8"))["features"]
        for split in ("train", "val", "test"):
            with np.load(args.data_dir / block / f"{split}.npz", allow_pickle=False) as z:
                dest = args.out_dir / f"{block}_{split}.csv.gz"
                with gzip.open(dest, "wt", encoding="utf-8", newline="") as f:
                    w = csv.writer(f)
                    w.writerow(["step", "elapsed_nanoseconds", "segment_id"] + names)
                    for i, row in enumerate(z["values"]):
                        w.writerow(
                            [i, int(z["timestamps"][i]), int(z["segments"][i])]
                            + ["" if np.isnan(v) else repr(float(v)) for v in row]
                        )
    print(f"CSV exported to {args.out_dir}; blank fields mean NaN (missing), not zero.")


if __name__ == "__main__":
    main()
