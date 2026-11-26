# Milestones

## M0 — Establish the competition baseline · complete

- Fetch official data and inspect the metric and rules.
- Record the leaderboard snapshot and public sources.
- Keep Kaggle data and credentials outside Git.

## M1 — Build a trustworthy local referee · complete

- Validate instruction shape, register reads/writes, arithmetic, value limits, and target coverage.
- Compare complete candidate portfolios and choose the shortest valid row.
- Cover validator and portfolio behavior with local tests.

## M2 — Reproduce the public frontier · complete

- Reproduce 127,796 from the public programs dataset.
- Merge the newer 127,795 public notebook output and record exact replay results.
- Refresh the frontier to 127,713 from the current Asterios dataset and Ozertuu notebook output; both inputs replayed locally.

## M3 — Search for new arithmetic savings · active

- Profile the 200 practice puzzles by family, target bit length, and cost per target.
- Prioritize cross-target shared-value and arithmetic-DAG search; register-only scheduling does not reduce the score, and a 20-puzzle bounded cone-search trial found no wins.
- A 24-puzzle pilot on the 24 longest current programs found no strict savings with `triwalk`, `setwalk`, or Ross Wade's slack annealer at 8 seconds per puzzle; see `evals/value-walk-pilot.json`.
- The latest 60-instruction public improvement changed 56 puzzle rows; analyze those programs for new search opportunities while preserving the verified 127,713 frontier.
- Build a fresh practice-set portfolio before measuring search variants; practice puzzles do not ship with candidate programs.
- Compare each idea on practice first, then apply it to scored puzzles only after exact replay.
- Keep per-puzzle deltas and reject changes that add instructions or break any row.

## M4 — Close the public leaderboard gap · pending

- Current local public baseline: 127,713. Leaderboard snapshot at 2026-11-26 16:17 UTC: 124,446. Gap: 3,267 instructions.
- Recheck the leaderboard before finalizing a candidate; the competition is live and the target moves.
- Submit only a fully replayed candidate and record the resulting public score separately from the local instruction total.
