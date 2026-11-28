# Local optimization tools

`native_optimize.py` runs a compiled Kaggle optimizer against the longest
current programs and merges only validator-confirmed strict improvements.

Example:

```powershell
python tools/native_optimize.py `
  --input data/processed/frontier-plus-2355Z-all.csv `
  --output data/processed/frontier-plus-native-long8.csv `
  --binary work/native/elfopt.exe `
  --count 250 --seconds 8 --jobs 8
```
