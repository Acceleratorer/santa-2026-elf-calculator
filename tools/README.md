# Local optimization tools

`native_optimize.py` runs a compiled Kaggle optimizer against the longest
current programs and merges only validator-confirmed strict improvements.

`native_optimize_checkpoint.py` runs the same line-oriented interface one
puzzle at a time. It atomically writes the complete portfolio after each
finished puzzle and records a `.state.json` sidecar, so an interrupted run can
resume with `--resume` without losing completed work.

`harvest_audit.py` scans one or more candidate directories, deduplicates CSVs
by SHA-256, and merges only rows that are both shorter and exact-valid. Pass
the frontier and refresh roots explicitly so a new Kaggle batch never depends
on a stale hard-coded snapshot:

```powershell
python tools/harvest_audit.py `
  --puzzles data/raw/puzzles.csv `
  --frontier work/refresh-125251/merge-125251.csv `
  --root work/kaggle-refresh/20261202-harvest `
  --root work/kaggle-refresh/20261202-opprime `
  --output work/harvest-20261202.csv `
  --report evals/harvest-20261202.json
```

The JSON report includes puzzle and frontier hashes, candidate counts, strict
row changes, invalid shorter rows, and the rebuilt output hash. Raw CSVs and
generated submissions remain ignored local artifacts.

Example:

```powershell
python tools/native_optimize.py `
  --input data/processed/frontier-plus-2355Z-all.csv `
  --output data/processed/frontier-plus-native-long8.csv `
  --binary work/native/elfopt.exe `
  --count 250 --seconds 8 --jobs 8
```

For a resumable run:

```powershell
python tools/native_optimize_checkpoint.py `
  --input work/wave212-harvest/kernel-merge-compact.csv `
  --output work/native-checkpoint/candidate.csv `
  --report evals/native-checkpoint.json `
  --binary work/bin/triwalk.exe `
  --count 64 --seconds 15 --jobs 8
```

Rerun the same command with `--resume` to skip IDs already recorded in the
sidecar. The runner validates every returned program before it can replace a
frontier row.
