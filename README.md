# Santa 2026 — The Elf Calculator

A small, reproducible toolkit for validating candidate arithmetic programs, merging public solution portfolios, and measuring instruction counts. The current best reproducible public portfolio is 127,795 instructions across the 1,000 scored puzzles. The leaderboard snapshot retrieved on 2026-11-26 was 124,462, so the local public baseline is 3,333 instructions behind.

## Quick start

Download the competition files and a current public portfolio. Keep all downloaded data under `data/raw/`; it is excluded from Git.

```powershell
New-Item -ItemType Directory -Force data/raw, data/raw/ozertuu, data/raw/asterios | Out-Null
uvx --with six --from kaggle kaggle competitions download santa-2026 --path data/raw --unzip
uvx --with six --from kaggle kaggle datasets download asteriospanoras/santa-2026-elf-programs-and-experiments --path data/raw/asterios --unzip
uvx --with six --from kaggle kaggle kernels output ozertuu/santa-2026-multi-engine-frontier-lb-127-796 --path data/raw/ozertuu --file-pattern '^submission\.csv$'
$env:PYTHONPATH = "src"
python -m elfcalc evaluate --puzzles data/raw/puzzles.csv data/raw/ozertuu/submission.csv
python -m elfcalc build --puzzles data/raw/puzzles.csv --output data/processed/submission.csv data/raw/ozertuu/submission.csv data/raw/asterios/best_programs.csv
```

Install the Kaggle CLI separately if `uvx` is unavailable. It needs an accepted competition account and a local Kaggle credential; this project never reads or stores credentials itself.

Run the local checks with:

```powershell
$env:PYTHONPATH = "src"
python -m unittest discover -s tests -v
```

## Layout

- `src/elfcalc/` — puzzle model, exact referee, CSV I/O, evaluation, and portfolio selection.
- `tests/` — standard-library unit tests for validation and candidate selection.
- `evals/` — reproducible baseline and evaluation notes.
- `logs/` — concise experiment history.
- `milestones/` — optimization roadmap and measurable checkpoints.
- `research/` — source notes and links; original notebook copies stay local and are excluded from Git.
- `data/raw/` and `data/processed/` — local-only Kaggle inputs and generated outputs.

## Rules used by the validator

Programs use 48 registers, start from each puzzle's listed values, and may use `+`, `-`, `*`, and exact `/`. Every written value must be positive and no greater than the puzzle's limit; subtraction must stay positive; every target must occur in an initial register or a later write. The score recorded here is the total number of instructions, so lower is better.

The validator is deliberately separate from the search code. Every candidate is replayed before it can enter the portfolio or be written as a submission.
