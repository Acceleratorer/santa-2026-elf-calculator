# Milestones

## M0 — Establish the competition baseline · complete

- Fetch the official puzzle files and inspect the objective and referee rules.
- Record the live leaderboard snapshot.
- Keep Kaggle data and credentials outside Git.

## M1 — Build a trustworthy local referee · complete

- Validate instruction shape, register reads and writes, arithmetic, value limits, and target coverage.
- Compare portfolios and choose the shortest valid program.
- Cover CSV, validator, and selection behavior with unit tests.

## M2 — Reproduce the public frontier · complete

- Pin 148 unique public candidate inputs and the official puzzle hash in evals/public-audit-inputs.json; retain 203 candidate paths and mark 55 byte-identical copies separately.
- Replay the shortest valid portfolio at 127,294 instructions across 1,000 puzzles.
- Record the output hash and source counts in evals/current-baseline.json.
- Keep full inputs and generated portfolios outside Git.

## M3 — Find new arithmetic savings · active

- Build a valid practice-set portfolio first; the practice set has 200 puzzles.
- Profile puzzle families, target bit length, and cost per target.
- Prioritize multi-target arithmetic-DAG search and shared intermediate values.
- Compare exact instruction deltas on practice puzzles before running a scored-set holdout.
- Record seeds, source hashes, runtime, per-puzzle deltas, and validator results for each pilot.
- Retain only strictly shorter, replay-valid programs.
- Prior value-walk, Rudolph, jointcut, and suffix-rebuild pilots found no strict savings on their tested samples.
- Local target-branch pruning saved one instruction on practice_0098 and none on the scored frontier. A repaired CP-SAT probe returned no scheduleable candidate on five hard practice puzzles; see the separate eval records.
- The Deterministic Atlas Solver output replayed at 131,946 and did not improve the merged frontier. The latest structural-analysis output shortened scored_0463 from 96 to 95 instructions; details are in the latest frontier refresh record.

## M4 — Close the public leaderboard gap · active

- Verified local frontier: 127,294 instructions.
- Kaggle public leaderboard snapshot at 2026-11-27 16:09 UTC: 124,053.
- Current gap: 3,241 instructions. Lower scores rank higher.
- Refresh the leaderboard and public inputs before reporting a new result.
- Keep local exact-replay scores separate from Kaggle submission scores.

## M5 — Submission

- No submission has been made.
- Prepare a candidate only after all 1,000 rows pass exact replay and the output hash is recorded.
- Record the Kaggle score separately if a submission is made.

## Next experiment sequence

- The 20-puzzle block-rebuild and three-puzzle shared-synthesis practice pilots found no strict savings at their recorded settings; treat those runs as negative controls and try different search states, target orders, or triwalk seeds.
- Start with puzzles that have the largest gap to the trivial target-count lower bound; this headroom is an upper bound, not expected savings.
- The public two-lineage CP-SAT study proves that 228 of 232 analyzed puzzles cannot improve by splicing those two existing lineages alone. Generate new intermediate values before spending more time on the same splice search; test the four open cases separately.
- Reproduce one additional optimizer stage from Goodpjw’s Apache-2.0 toolkit on practice puzzles, then carry only replay-valid strict savings to a scored holdout.
- Keep Kaggle submission score separate from exact local replay and submit only after checking the current public leaderboard and validating all 1,000 rows.
