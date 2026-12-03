# Santa 2026 — The Elf Calculator

A small Python toolkit for checking arithmetic programs, comparing public portfolios, and rebuilding the shortest valid program for each puzzle.

The latest verified local portfolio is **125,231 instructions** across all 1,000 scored puzzles. Alex Chilton’s fresh Rudolph kernel supplied one exact-valid strict reduction on `scored_0606` (148 → 147). Kaggle submission `59296190` returned **125,231**, matching local replay. The latest Kaggle CLI snapshot at 12:01 UTC still shows `Smart Santa 🎅` at **122,651**, with `ghostmaxxx` at **122,652**; the exact-valid local frontier leaves a **2,580-instruction gap** and top 1 remains unreached. A replay of the 145 complete portfolios in the post-merge pool found no further strict update; three partial files were skipped by exact-ID filtering. Provenance is recorded in `evals/harvest-20261203-kernels-new.json`, `evals/harvest-20261203T1112Z.json`, `evals/harvest-20261204-postmerge-current.json`, `evals/leaderboard-refresh-20261203T1201Z.json`, and `evals/current-baseline.json`.


The preceding X-Ray dataset and three public-kernel audit covered 14
SHA-256-unique complete portfolios and found no strict update. See
`evals/harvest-20261202-new.json` and
`milestones/2026-12-02-new-artifact-harvest.md`.

An earlier public refresh checked 19 current candidates plus 78 historical submissions; 77 harvest portfolios were valid and no row was shorter than the frontier. It is retained as historical evidence in `evals/public-refresh-negative-2026-12-02T2122Z.json` and `evals/peephole-negative-2026-12-02T2129Z.json`.

A read-only scan of all 261 Hansen `*.json.gz` artifacts decompressed successfully, walked 4,413,679 JSON nodes, and found 1,026 program-shaped values. None was a strict, validator-valid improvement over 125,262; details are in `evals/hansen-json-gz-audit-20261202.json`. A fresh public HYPERWALK/DAG-LNS merge then reached 125,260; a 25-row HYPERWALK hotspot probe found no further strict improvement.

The Prvsiyan and later public refreshes are retained as historical provenance;
the current frontier is recorded in the checkpoint above and in
`evals/current-baseline.json`.

## Historical refresh — 2026-12-01 16:57 UTC

A fresh Asterios public kernel artifact supplied one strict row improvement: `scored_0294` (143 → 142). Exact replay passed all 1,000 rows at **125,263 instructions**. Kaggle submission `59215390` returned **125,263**, matching local replay. The public leader is `ghostmaxxx` at 123,288, so the verified gap is 1,975 instructions. Full provenance is in `evals/frontier-refresh-2026-12-01T1657Z.json`.

## Previous verified refresh — 2026-12-01 13:11 UTC

Fresh public Kaggle artifacts supplied four strict row improvements over the 125,269 frontier:

- `scored_0238`: 133 → 131
- `scored_0076`: 136 → 135
- `scored_0273`: 167 → 166
- `scored_0316`: 101 → 100

Exact replay passed all 1,000 rows at **125,264 instructions**. The output SHA-256 is `1EE3393AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`. Kaggle submission `59207665` returned **125,264**, matching local replay. The public leader remains `ghostmaxxx` at 123,300, so top 1 has not been reached. Full provenance is in `evals/frontier-refresh-2026-12-01T1311Z.json`.

## Quick start

Use Python 3.10 or later. The solver and tests use the standard library.

Download the competition files with the Kaggle CLI:

    uvx --python 3.12 --with kaggle --with six kaggle competitions download santa-2026 --path data/raw --unzip

Set the source folder and run the checks:

    $env:PYTHONPATH = 'src'
    python -m unittest discover -s tests -v
    python -m elfcalc evaluate --puzzles data/raw/puzzles.csv data/raw/candidate.csv

Replace `data/raw/candidate.csv` with the candidate file you want to evaluate. Candidate files stay local. Keep Kaggle credentials outside this repository.

## Reproduce the historical 125,303 public pool

The exact public-input manifest is in evals/public-audit-inputs.json. It pins the historical 125,303 public pool (380 unique candidate files across 523 candidate paths); it is a historical reproducibility record, not the current 125,231 frontier. The current frontier's exact replay and 11:12 UTC harvest evidence are recorded in `evals/harvest-20261203-kernels-new.json` and `evals/harvest-20261203T1112Z.json`; the generated CSV and raw Kaggle files stay ignored under `work/` and `data/raw/`.

    $manifest = Get-Content evals/public-audit-inputs.json -Raw | ConvertFrom-Json
    if ((Get-FileHash -LiteralPath $manifest.puzzles_path -Algorithm SHA256).Hash -ne $manifest.puzzles_sha256) { throw 'Puzzle hash mismatch' }
    foreach ($entry in $manifest.files) {
        if ((Get-FileHash -LiteralPath $entry.path -Algorithm SHA256).Hash -ne $entry.sha256) { throw ('Input hash mismatch: ' + $entry.path) }
    }
    $files = @($manifest.files | ForEach-Object { $_.path })
    $env:PYTHONPATH = 'src'
    python -m elfcalc build --puzzles $manifest.puzzles_path --output $manifest.output_path $files
    if ((Get-FileHash -LiteralPath $manifest.output_path -Algorithm SHA256).Hash -ne $manifest.output_sha256) { throw 'Output hash mismatch' }

The baseline record includes the Kaggle leaderboard snapshot, the input and output hashes, and the newest public candidate checks.

## Project layout

- src/elfcalc/ — puzzle model, exact referee, CSV I/O, evaluation, and portfolio selection.
- tests/ — standard-library unit tests for parsing, validation, and portfolio selection.
- evals/ — current baseline, pinned public inputs, timestamped refreshes, and optimizer pilot records.
- logs/ — dated experiment results.
- milestones/ — measurable work plan toward a lower instruction count.
- research/ — Kaggle sources and optimizer references.
- module/ — a short map of the implementation modules under `src/elfcalc/`.
- data/raw/ and data/processed/ — ignored downloads and generated files.

## Validator rules

Programs use 48 registers. They may add, subtract, multiply, or divide exactly. Every written value must stay positive and within the puzzle limit, and every target must occur in an initial register or a later write. The recorded objective is the total instruction count, so lower is better.

Every candidate is replayed by the local validator before selection or submission-file generation. The reusable native runner in `tools/native_optimize.py` avoids shell redirection issues on Windows and keeps only strict validator-confirmed improvements.

## 2026-11-30 14:50 UTC refresh

The prior refresh reached **125,288 instructions**, saving one instruction on `scored_0549` versus 125,289. Output SHA-256: `B42543A28997624C137D54BA39CE67BF6E37B96890FF3B66BAE5540109C6EDBC`. Kaggle submission `59163024` returned 125,288. Full provenance is in `evals/frontier-refresh-2026-11-30T1450Z.json`.

The prior 14:28 UTC frontier was 125,289 (submission `59162701`).


## Latest verified refresh

The 2026-11-30 17:13 UTC refresh reached **125,286 instructions**, saving one instruction on `scored_0142` versus 125,287. All 1,000 rows passed exact replay. Output SHA-256: `0C637C97DAAA217E9E9195519B9EA646BBB6528C796F77A8FD8E764C2985AE74`. Kaggle submission `59167865` returned 125,286. The current public leader is 123,397, so the verified gap is 1,889 instructions. Full provenance is in `evals/frontier-refresh-2026-12-01T1710Z.json`.

The 17:20 UTC refresh replayed seven fresh public dataset/kernel outputs without a strict row improvement. The leader submission `59168041` is publicly scored at 123,397, but Kaggle's submission-download endpoint returned 403, so its row programs could not be inspected or merged. Details are in `evals/frontier-refresh-2026-12-01T1720Z.json` and `evals/public-leader-artifact-2026-12-01T1720Z.json`.

The 17:36 UTC public refresh replayed five complete outputs from the newest OpPrime, Ishan, Goodpjw, and Ozertuu artifacts. All were valid but produced zero strict improvements; the frontier remains 125,286. Details are in `evals/frontier-refresh-2026-12-01T1737Z.json`.

The 17:53 UTC refresh found a shared one-instruction saving on `scored_0948` (115→114), reaching **125,285**. Exact replay and Kaggle submission `59169264` agree; output SHA-256 is `75F9C4DC09AB7CB290B89D3E2D42B20486B46F0987D6FC0F0D4112862B1C39CF`. The public leader was 123,393 at the latest check, so the gap is 1,892. Full provenance is in `evals/frontier-refresh-2026-12-01T1750Z.json`.

## Latest verified refresh

The 2026-11-30 19:05 UTC refresh reached **125,284 instructions**, saving one instruction on `scored_0428` versus 125,285. All 1,000 rows passed exact replay. Output SHA-256: `C81CB38FC50EDA8AE4D83A56635448C72AE80C74D83EEFAE569E45F3E2188B1A`. Kaggle submission `59171547` returned 125,284. The current public leader is 123,390, leaving a 1,894-instruction gap. Full provenance is in `evals/frontier-refresh-2026-12-01T2000Z.json`.

## 2026-12-01 post-frontier audit

The 18:45 UTC post-frontier audit checked 14 newer candidate paths. All complete Elf Calculator files were valid, but none beat 125,285. TKM scored 130,218, Wang's GPU checkpoint 133,811, and the shortest Yusuke pool projection 125,288. Details and hashes are in `evals/post-frontier-negative-2026-12-01T1845Z.json`; no duplicate submission was made.

## 2026-11-30 22:11 UTC — frontier 125,281

The refreshed Asterios portfolio supplied one strict improvement on `scored_0853` (166→165). Exact replay passed all 1,000 rows at **125,281**; Kaggle submission `59177126` returned the same score. The live leader is `ghostmaxxx` at **123,378**, so the verified gap is **1,897**. Full provenance is in `evals/frontier-refresh-2026-12-02T2211Z.json`.

## 2026-11-30 22:29 UTC — frontier 125,277

Jin's `our_programs.csv` supplied two strict improvements: `scored_0081` 111→110 and `scored_0895` 111→108. Exact replay passed all 1,000 rows at **125,277**; Kaggle submission `59177557` returned the same score. The live leader is `ghostmaxxx` at `123,378`, so the verified gap is `1,899`. Full provenance is in `evals/frontier-refresh-2026-12-02T2229Z.json`.

## 2026-11-30 22:34 UTC — frontier 125,276

Ozertuu's refreshed frontier artifact supplied `scored_0895` at 107 instructions (108→107). Exact replay passed all 1,000 rows at **125,276**; Kaggle submission `59177789` returned the same score. The live leader is `ghostmaxxx` at `123,378`, so the verified gap is `1,898`. Full provenance is in `evals/frontier-refresh-2026-12-02T2234Z.json`.

## 2026-12-01 08:42 UTC — frontier 125,269

Fresh Goodpjw/Ozertuu/Zhurunda artifacts supplied four strict improvements: `scored_0206` 149→145, `scored_0488` 122→121, `scored_0632` 172→171, and `scored_0853` 165→164. Exact replay passed all 1,000 rows at **125,269**; Kaggle submission `59197798` returned the same score. The live leader is `ghostmaxxx` at `123,378`, so the verified gap is `1,891`. Full provenance is in `evals/frontier-refresh-2026-12-01T0842Z.json`.

## 2026-12-01 09:18 UTC — whole-workspace harvest audit

- Deduplicated **450 loadable candidate CSVs** from `data/raw` and the fresh Kaggle refresh workspace; 12 bank/pool files with duplicate IDs were recorded and skipped.
- The exact validator found **0 invalid improving rows and 0 strict improvements** over 125,269; the rebuilt output stayed valid at 125,269.
- Re-run the audit with `python tools/harvest_audit.py`; details are in `evals/harvest-all-20261201.json`.
- Kaggle CLI currently reports `ghostmaxxx` at 123,300; top 1 remains unreached.\n