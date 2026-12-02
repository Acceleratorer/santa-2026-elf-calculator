# Local optimization tools

`native_optimize.py` runs a compiled Kaggle optimizer against the longest
current programs and merges only validator-confirmed strict improvements.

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
