# Experiment log

## 2026-11-26 — establish a replayable public baseline

- Downloaded the official `puzzles.csv`, `practice_puzzles.csv`, and `sample_submission.csv` with the Kaggle CLI. The scored set contains 1,000 puzzles; practice contains 200.
- Downloaded the Apache-2.0 public programs-and-experiments dataset. Its `best_programs.csv` replays exactly and totals 127,796 instructions.
- Pulled current public notebook outputs and replayed each against all scored puzzles. The Ozertuu output totals 127,795; the other checked portfolios total 127,796. The shortest-valid merge also totals 127,795.
- Kaggle CLI leaderboard snapshot: best score 124,462. Gap from the local public baseline: 3,333 instructions.
- A stratified 20-puzzle trial of the dataset's DAG-aware exact cone re-synthesis (up to four instructions) saved 0 instructions and took 40.8 seconds. It is not included in the default pipeline.
- The retained live-range notebook's MILP recipe pass reported 902 recipe selections but 0 instruction savings on its public frontier. Register-only reductions do not change the objective.
- No Kaggle submission was made; the local validator and reproducible portfolio path are the current baseline for experiments.
