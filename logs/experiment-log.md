# Experiment log

## 2026-11-26 — establish a replayable public baseline

- Downloaded the official `puzzles.csv`, `practice_puzzles.csv`, and `sample_submission.csv` with the Kaggle CLI. The scored set contains 1,000 puzzles; practice contains 200.
- Downloaded the Apache-2.0 public programs-and-experiments dataset. Its `best_programs.csv` replays exactly and totals 127,796 instructions.
- Pulled current public notebook outputs and replayed each against all scored puzzles. The Ozertuu output totals 127,795; the other checked portfolios total 127,796. The shortest-valid merge also totals 127,795.
- Kaggle CLI leaderboard snapshot: best score 124,462. Gap from the local public baseline: 3,333 instructions.
- A stratified 20-puzzle trial of the dataset's DAG-aware exact cone re-synthesis (up to four instructions) saved 0 instructions and took 40.8 seconds. It is not included in the default pipeline.
- The retained live-range notebook's MILP recipe pass reported 902 recipe selections but 0 instruction savings on its public frontier. Register-only reductions do not change the objective.
- No Kaggle submission was made; the local validator and reproducible portfolio path are the current baseline for experiments.

## 2026-11-26 — refresh the frontier and test value-set search

- Pulled the current Asterios `best_programs.csv` and Ozertuu's latest public kernel output with the Kaggle CLI. Exact replay scores were 127,734 and 127,713; their shortest-valid merge also scored 127,713 across all 1,000 puzzles.
- Audited 16 public kernel output files and three Asterios dataset portfolio snapshots. The recorded 127,713 merge selects 979 rows from the 16:08 UTC Asterios dataset and 21 from Ozertuu's 16:14 UTC output; no other checked candidate improves those rows.
- Refreshed the Kaggle leaderboard at 16:17 UTC: 124,446. The local public frontier is 3,267 instructions behind.
- On the previous 127,773 frontier, tested the 24 longest programs with `triwalk`, `setwalk`, and Ross Wade's slack annealer at 8 seconds per puzzle. None found a strict reduction. `triwalk` produced 20 equal-length variants; exact replay accepted them before they were used as crossover seeds. These 24 rows are unchanged in the current frontier.
- No Kaggle submission was made. Full pilot details and optimizer sources are in `evals/value-walk-pilot.json` and `research/SOURCES.md`.
