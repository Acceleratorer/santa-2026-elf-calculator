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

- Pin 122 unique public candidate inputs and the official puzzle hash in evals/public-audit-inputs.json; retain 167 candidate paths and mark 45 byte-identical copies separately.
- Replay the shortest valid portfolio at 127,322 instructions across 1,000 puzzles.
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

- Verified local frontier: 127,322 instructions.
- Kaggle public leaderboard snapshot at 2026-11-27 13:19 UTC: 124,099.
- Current gap: 3,223 instructions. Lower scores rank higher.
- Refresh the leaderboard and public inputs before reporting a new result.
- Keep local exact-replay scores separate from Kaggle submission scores.

## M5 — Submission

- No submission has been made.
- Prepare a candidate only after all 1,000 rows pass exact replay and the output hash is recorded.
- Record the Kaggle score separately if a submission is made.
