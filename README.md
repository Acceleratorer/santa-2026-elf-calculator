# Santa 2026 — The Elf Calculator

A small Python toolkit for checking arithmetic programs, comparing public portfolios, and rebuilding the shortest valid program for each puzzle.

The latest verified local portfolio is **126,586 instructions** across all 1,000 scored puzzles. Kaggle’s leading public score was 123,500 at the 2026-11-29 21:11 UTC check, leaving a 3,086-instruction gap. The candidate was submitted as Kaggle submission `59122830` and scored 126,586; top 1 has not been reached. The local score is an exact replay and the submission score is recorded separately in `evals/current-baseline.json`.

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

The exact public-input manifest is in evals/public-audit-inputs.json. It pins 328 unique candidate files across 446 candidate paths, lists 118 duplicate paths separately, and records source links plus available retrieval/run versions. Legacy files without an immutable Kaggle version are marked as such. Raw files are excluded from Git under data/raw; download or restore the pinned versions before replaying.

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

The 2026-11-29 20:34 UTC replay adds the corrected OpPrime artifact and reaches 126,593 instructions. It shortens `scored_0783` from 102 to 100 and `scored_0812` from 94 to 92. The exact output hash is `75338B9F9B35BA62734CC165F010868736D0A9456B25ED7DD1E39CE8E746AD06`; Kaggle submission `59121492` returned public score 126,593. Full provenance is in `evals/frontier-refresh-2026-11-29T2034Z.json`.


## Latest verified refresh

The 2026-11-29 21:11 UTC replay adds 10 unique public artifacts and reaches 126,586 instructions. It shortens `scored_0588` (131→130), `scored_0734` (135→134), `scored_0825` (110→108), `scored_0835` (100→98), and `scored_0896` (128→127). The exact output hash is `8A01019478C691E635202DA603B460B2EE3587A5470E01BF3732EE357BC576D5`; Kaggle submission `59122830` returned public score 126,586. Full provenance is in `evals/frontier-refresh-2026-11-29T2112Z.json`.
