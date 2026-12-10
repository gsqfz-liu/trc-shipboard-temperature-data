# Processed shipboard thrust-bearing temperature and operating-condition data

Version 1.0.1

This release contains the prepared inputs for the three expanding chronological
blocks used in the primary temporal residual correction (TRC) experiment on
shipboard thrust-bearing temperature.

## Files and interpretation

- Each of the directories `block1/`, `block2/`, and `block3/` contains
  `train.npz`, `val.npz`, and `test.npz`. The file `test.npz` is the
  evaluation split in the manuscript.
- Each block contains its training-derived `normalizer.json` and a
  `manifest.json` with SHA-256 checksums for its three NPZ files and normalizer.
- `data_dictionary.json` lists the 17 channels in order and describes the
  arrays, units, and window rules. The target temperature is the last column of
  `values`. Missing values remaining after preprocessing are stored as NaN.
- `prepared_data_manifest.json` describes the three partitions and their
  timestamp convention.

Timestamps are integer nanoseconds elapsed from a shared reference origin.
This representation preserves time gaps and cross-block alignment. The
`raw_start` array stores a source row offset. The evaluation design uses 96
historical steps and 60 forecast steps. The blocks overlap in time.

This version includes the nine prepared input files and their documentation.
Original raw operating records, per-window model predictions, and model
weights are outside this release. The event index supplies the selected origins. Deriving the original triggers afresh still requires the unfilled power stream.

## Attribution and license

The operational vessel data were provided by COSCO Shipping Energy Transportation Co., Ltd. and processed for this study by the TRC research team.

Suggested citation: TRC research team. *Processed shipboard thrust-bearing temperature and operating-condition data*. Version 1.0.1.
[Versioned data release](https://github.com/gsqfz-liu/trc-shipboard-temperature-data/releases/tag/v1.0.1).

The processed dataset is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
When reusing it, cite the versioned release, credit COSCO Shipping Energy Transportation Co., Ltd. as the source
of the operational measurements, link to the license, and indicate any changes.
See [DATA_LICENSE.md](DATA_LICENSE.md).

## Channel order and role
The first three channels also provide post-origin covariates. The last is the response. History covers a−95 through a, followed by a+1 through a+60.

| Column | Release key | Quantity |
|---|---|---|
| 1 | Me1Nms | Engine speed (rpm) |
| 2 | Ps | Measured main-engine output power (kW) |
| 3 | Me1Main_brg_lo_in_temp | Oil inlet (°C) |
| 4 | Dm_mean | Mean midship draft (m) |
| 5 | Trim | Aft minus forward draft (m) |
| 6 | Me1Main_brg_lo_in_press_bk1 | Main and thrust bearing oil inlet pressure (MPa) |
| 7 | Me1Csw_line_temp | Seawater header (°C) |
| 8 | SwPump_Count | Running seawater pumps (count) |
| 9 | Vg | Speed over ground (kn) |
| 10 | Me1Axial_vib | Axial vibration (mm) |
| 11 | MainBrgTemp_Mean | Mean main-bearing oil outlet (°C) |
| 12 | MainBrgTemp_Std | SD of main-bearing oil outlets (°C) |
| 13 | SternBrgTemp_Mean | Mean stern-tube bearing temperature (°C) |
| 14 | Me1intermed_shaft_brg_temp | Intermediate-shaft bearing temperature (°C) |
| 15 | Me1Air_temp | Engine-room air temperature (°C) |
| 16 | Me1Air_humid | Engine-room humidity (source scale) |
| 17 | Me1Thrust_bearing_pad_temp | Thrust-bearing pad temperature (°C) |

## Event replay
event_anchors.json gives 65, 135 and 183 evaluation events. Each entry contains the local test row (anchor), zero-based index into test anchors (test_index), and within-block dependency cluster. Keep clusters together in paired resampling. The optional TRC_Core_Errors_v1.0.1.zip covers two corrected models. Use check_errors.py in the code repository. The legacy dictionary path code/prepare_data.py corresponds to authorized_only/prepare_data.py.

Arrays, normalizers, training manifests and dictionary match v1.0.0 byte for byte. The original release included a CC BY 4.0 notice. This revision adds the full legal text, event anchors, validation record, checksums and citation metadata.


The Git branch holds documentation and checksums. The complete processed arrays and event indices, where applicable, belong to the versioned Release assets. Run sha256sum -c SHA256SUMS.txt inside the extracted archive.
