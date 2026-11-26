# Evaluations

Use `python -m elfcalc evaluate --puzzles <puzzles.csv> <candidate.csv...>` to validate a complete candidate and total its instruction count. Use `python -m elfcalc build` to select the shortest valid program per puzzle from several candidate files.

Keep raw inputs in `data/raw/` and generated submissions in `data/processed/`; both are ignored by Git. For solver experiments, compare on `practice_puzzles.csv` first and preserve the scored puzzle set as a final holdout. Store a compact JSON or CSV record with the input version, command, score, invalid-row count, and source revision.

The 2026-11-26 16:17 UTC public baseline and exact reproduction inputs are recorded in `current-baseline.json`. The value-set optimizer pilot, including per-puzzle scope and search budgets, is recorded in `value-walk-pilot.json`.
