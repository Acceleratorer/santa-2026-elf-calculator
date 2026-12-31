# Wave237 results — 2026-12-31

## Exact frontier

The best portfolio remains 123,519 instructions across 1,000 puzzles. Its
SHA-256 is `476e53917a8cf8b7a6f173b7bae40ed772b121da7762a05bfc773f1326c2d358`.
Submission 60788802 is COMPLETE at the same score. Cong Lu leads with 118,087,
so 5,433 instructions must be removed to pass.

## Tested paths

- A fixed-DAG scheduling pilot tested 160 commuting bubbles on the 10 longest
  rows. All candidates were exact-valid; none shortened an incumbent. The
  tested two-step target window had no direct target-producing relation.
- A public refresh exact-audited 14 CSV paths with 12 unique contents from
  recent public kernels. All candidates were valid and supplied zero strict
  row updates.
- Public kernel, user, and discussion searches found no artifact attributable
  to the top three in the results surfaced by Kaggle CLI. This is a bounded
  search result, not proof that no artifact exists.
- Tony Meta-Port and two Ghazaros kernels remained RUNNING at 23:18 UTC. Alex's
  latest register-allocator output completed and supplied no improvement.

## Next search

Recheck the three pending public outputs after completion. For local work,
move to a distinct intermediate-value synthesis basin; do not simply widen the
Wave237 commuting-bubble window, which produced no direct target relation.

Machine-readable evidence: `../evals/wave237-schedule-bubble.json`,
`../evals/wave237-public-refresh-summary.json`,
`../evals/wave237-top3-source-audit.json`, and
`../evals/wave237-public-refresh-audit.json`.
