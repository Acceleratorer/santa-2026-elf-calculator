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

## M3 — Search for new arithmetic savings · active

- Profile the 200 practice puzzles by family, target bit length, and cost per target.
- Prioritize cross-target shared-value and arithmetic-DAG search; register-only scheduling does not reduce the score, and a 20-puzzle bounded cone-search trial found no wins.
- Build a fresh practice-set portfolio before measuring search variants; practice puzzles do not ship with candidate programs.
- Compare each idea on practice first, then apply it to scored puzzles only after exact replay.
- Keep per-puzzle deltas and reject changes that add instructions or break any row.

## M4 — Close the public leaderboard gap · pending

- Current local public baseline: 127,795. Leaderboard snapshot: 124,462. Gap: 3,333 instructions.
- Recheck the leaderboard before finalizing a candidate; the competition is live and the target moves.
- Submit only a fully replayed candidate and record the resulting public score separately from the local instruction total.
