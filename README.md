# Processed Shipboard Thrust-Bearing Temperature and Operating-Condition Data

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

This repository hosts documentation, metadata manifests, checksums, and the `v1.0.0` release archive for the processed three-block inputs used in the **Temporal Residual Correction (TRC)** benchmark on shipboard thrust-bearing pad temperature forecasting.

- **Authoritative data archive (`v1.0.0`)**: Download `TRC_Processed_Data_v1.0.0.zip` (`20,871,465` bytes; SHA-256: `2c535b0c060848d2c2a5baaf41e7d44330ca3cd92b439c93308516b495a175e0`) from the [v1.0.0 GitHub Release](https://github.com/gsqfz-liu/trc-shipboard-temperature-data/releases/tag/v1.0.0).
- **Software during peer review**: Training and evaluation scripts are supplied to editors and reviewers via the confidential submission attachment (`TRC_Reviewer_Code.zip`), and the public code repository will be opened under the MIT License upon formal publication.

## Contents of Release `v1.0.0`

The `main` branch holds the repository license, metadata (`block1/`–`block3/` `normalizer.json` and `manifest.json`), `data_dictionary.json`, `prepared_data_manifest.json`, `SHA256SUMS.txt` (for `TRC_Processed_Data_v1.0.0.zip` and its 21 unpacked release files), and verification/export utilities.

Extracting `TRC_Processed_Data_v1.0.0.zip` into a separate folder (for example `./data_v1`) yields:

- `block1/`, `block2/`, `block3/`: three expanding chronological time blocks, each containing `train.npz`, `val.npz`, `test.npz`, training-fitted `normalizer.json`, and SHA-256 `manifest.json`.
- `data_dictionary.json`: ordered schema for the 17 channels (`values` array of shape `[rows, 17]`, `float32`, NaNs preserved), target index (`17`, `Me1Thrust_bearing_pad_temp`), window horizon (`history=96`, `horizon=60`), and loader normalization notes (`SwPump_Count` scaled as `(x - 1) / 2`).
- `prepared_data_manifest.json`: split row counts, eligible window counts, segment counts, missing target counts, and structural consistency checks.
- `LICENSE-DATA.md` & release `README.md`: release-level documentation and attribution terms.

## 17 Input Channels (`data_dictionary.json`)

| Pos (1-based) | Key | Role |
|---:|---|---|
| 1 | `Me1Nms` | History + recorded post-origin operating condition (main-engine speed) |
| 2 | `Ps` | History + recorded post-origin operating condition (measured output power) |
| 3 | `Me1Main_brg_lo_in_temp` | History + recorded post-origin operating condition (oil-inlet temperature) |
| 4–16 | `Dm_mean`, `Trim`, `Me1Main_brg_lo_in_press_bk1`, `Me1Csw_line_temp`, `SwPump_Count`, `Vg`, `Me1Axial_vib`, `MainBrgTemp_Mean`, `MainBrgTemp_Std`, `SternBrgTemp_Mean`, `Me1intermed_shaft_brg_temp`, `Me1Air_temp`, `Me1Air_humid` | Historical context channels |
| 17 | `Me1Thrust_bearing_pad_temp` | Historical context + prediction target (`°C`) |

## Important Conventions & Boundaries

1. **Relative timestamps**: `timestamps` are `int64` elapsed nanoseconds from a shared undisclosed reference origin, preserving sampling gaps and cross-block alignment. Do not interpret them as Unix epoch dates.
2. **Excluded identifiers**: Original raw vessel logs, operational calendar dates, named ports, voyage routes, vessel positions, and MMSI numbers are excluded.
3. **Overlapping blocks**: Expanding training blocks (`block1`–`block3`) overlap chronologically; they must not be treated as independent voyages.
4. **Scope of `v1.0.0` release**: Raw operating CSV logs, private power-event origin manifests, per-window prediction archives, and learned model checkpoints are outside this archive. Prediction archives and model weights are available from the corresponding author on reasonable request, subject to the data provider's attribution terms.

## Verify Your Download

Download `TRC_Processed_Data_v1.0.0.zip` and verify integrity and array structure using Python (`numpy` required):

```bash
python verify_release.py --zip TRC_Processed_Data_v1.0.0.zip
# or after extracting to ./data_v1:
python verify_release.py --dir ./data_v1
```

Optional compressed CSV export (leaving missing values blank rather than zero-filled):

```bash
python export_csv.py --data-dir ./data_v1 --out-dir ./csv_export
```

## Attribution & License

The processed dataset in release `v1.0.0` is distributed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE) and [`LICENSE-DATA.md`](LICENSE-DATA.md).

Operational shipboard measurements originate from records made available by **COSCO Shipping Energy Transportation Co., Ltd.** (*Hui Kang Hai*) and processed by the TRC research team (Meng Zhang, Dong Liu, Jilong Liu, Tong Cui, Yan Ren). When reusing these files, cite the versioned release (`v1.0.0`), credit COSCO Shipping Energy Transportation Co., Ltd. as the operational data source, link to the CC BY 4.0 license, and indicate any modifications made.
