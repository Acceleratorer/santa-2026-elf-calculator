# Wave127 — verified 124,160 submission

## Result

Five strict one-instruction row reductions lowered the exact-valid portfolio from **124,165** to **124,160**. Exact replay passed all 1,000 scored puzzles. Kaggle submission **60221630** is COMPLETE at the same score.

The 13:43 UTC leaderboard snapshot places `wata` first at **119,366**. The verified gap is **4,794** instructions; at least **4,795** more must be saved to pass. Top 1 is not reached.

The accepted programs came from public Kaggle artifacts. Prize eligibility for reused public instruction sequences remains unresolved; this milestone records a verified score only.

## Evidence

- [`wave127-summary.json`](../evals/wave127-summary.json)
- [`replay-20261221-wave127.json`](../evals/replay-20261221-wave127.json)
- [`submission-60221630.json`](../evals/submission-60221630.json)
- [`leaderboard-refresh-20261221T1343Z.json`](../evals/leaderboard-refresh-20261221T1343Z.json)
- [`wave127-public-data-audit.json`](../evals/wave127-public-data-audit.json)
- [`wave127-optimizer-panel.json`](../evals/wave127-optimizer-panel.json)

## Next direction

Use a search family that can share intermediate values across targets and target many rows at once. Hold out hard puzzles before scaling any new method, and exact-replay all 1,000 puzzles before submitting.
