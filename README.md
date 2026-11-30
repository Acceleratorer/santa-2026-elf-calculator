# Santa 2026 — The Elf Calculator

A small Python toolkit for checking arithmetic programs, comparing public portfolios, and rebuilding the shortest valid program for each puzzle.

The latest verified local portfolio is **126,568 instructions** across all 1,000 scored puzzles. Kaggle’s leading public score was 123,500 at the 2026-11-30 00:22 UTC check, leaving a 3,068-instruction gap. The candidate was submitted as Kaggle submission `59130036` and scored 126,568; top 1 has not been reached. The local score is an exact replay and the submission score is recorded separately in `evals/current-baseline.json`.

## Quick start

Use Python 3.10 or later. The solver and tests use the standard library.

Download the competition files with the Kaggle CLI:

    uvx --python 3.12 --with kaggle --with six kaggle competitions download santa-2026 --path data/raw --unzip

Set the source folder and run the checks:

    $env:PYTHONPATH = 'src'
    python -m unittest discover -s tests -v
    python -m elfcalc evaluate --puzzles data/raw/puzzles.csv data/raw/candidate.csv

Replace `data/raw/candidate.csv` with the candidate file you want to evaluate. Candidate files stay local. Keep Kaggle credentials outside this repository.

## Reproduce the recorded frontier

The exact public-input manifest is in evals/public-audit-inputs.json. It pins 367 unique candidate files across 501 candidate paths, lists 134 duplicate paths separately, and records source links plus available retrieval/run versions. Legacy files without an immutable Kaggle version are marked as such. Raw files are excluded from Git under data/raw; download or restore the pinned versions before replaying.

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


## Latest verified refresh

The 2026-11-30 00:10 UTC replay adds four unique public kernel artifacts and reaches 126,568 instructions. It shortens `scored_0373` from 205 to 204, `scored_0379` from 104 to 103, and `scored_0734` from 134 to 132. The exact output hash is `3B923115CCC9B649CE6950865ECCD1BDCDA600F629CB7C4DD03ED32FB9A2ACE3`; Kaggle submission `59130036` returned public score 126,568. Full provenance is in `evals/frontier-refresh-2026-11-30T0010Z.json`.
