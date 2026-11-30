# Santa 2026 — The Elf Calculator

A small Python toolkit for checking arithmetic programs, comparing public portfolios, and rebuilding the shortest valid program for each puzzle.

The latest verified local portfolio is **125,289 instructions** across all 1,000 scored puzzles. Kaggle’s current public leader is 123,400, leaving a 1,889-instruction gap. The newest candidate passed exact replay and was submitted as Kaggle `59162701` with matching score 125,289; local score and provenance are recorded in `evals/current-baseline.json` and `evals/frontier-refresh-2026-11-30T1428Z.json`.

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

The exact public-input manifest is in evals/public-audit-inputs.json. It pins 380 unique candidate files across 523 candidate paths, lists 143 duplicate paths separately, and records source links plus available retrieval/run versions. Legacy files without an immutable Kaggle version are marked as such. Raw files are excluded from Git under data/raw; download or restore the pinned versions before replaying.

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

The 2026-11-30 14:28 UTC refresh merged 14 complete public sources and reached **125,289 instructions**, saving 12 across 11 puzzles versus the 125,301 frontier. All 1,000 rows passed exact replay. Output SHA-256: `4944A7175AB6033CB1509722BA0F3FF9CA7D366C364DD3AB2FBFCC38C724D5BE`. The current public leader is 123,400, so the verified gap is 1,889 instructions. Full provenance is in `evals/frontier-refresh-2026-11-30T1428Z.json`.

The prior 06:00 UTC frontier was 125,301 (submission `59148759`). The 02:03 UTC frontier was 125,303 (submission `59134871`).
