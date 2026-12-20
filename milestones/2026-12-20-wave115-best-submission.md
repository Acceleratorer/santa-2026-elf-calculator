# 2026-12-20 — Wave115 best-frontier submission

## Result

- The best verified portfolio remains **124,175 instructions** across 1,000 puzzles.
- Waves113–114 audited four unique complete CSVs and 23,721 Ghazaros pool programs. Neither wave found a strict row update; all replayed candidate portfolios were valid.
- The exact replayed artifact is `work/wave114/merged-datasets.csv`, SHA-256 `5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f`.
- Kaggle submissions **60174454** and **60174474** both completed at **124,175**. They are identical; 60174474 is the latest.
- At 16:24 UTC, the CLI leaderboard leader was `wata` at **119,366**. The gap is **4,809**, so at least 4,810 instructions must be removed to pass.

## Next

Search a materially different value-DAG construction or cross-target reuse method. Keep exact replay over all 1,000 scored puzzles as the gate before submission. The official metric is the total instruction count, with lower scores better ([Kaggle evaluation rules](https://www.kaggle.com/competitions/santa-2026/overview/evaluation)).

## Evidence

- [`evals/live-refresh-20261220-wave113.json`](../evals/live-refresh-20261220-wave113.json)
- [`evals/live-refresh-20261220-wave114.json`](../evals/live-refresh-20261220-wave114.json)
- [`evals/ghazaros-pool-audit-20261220-wave114.json`](../evals/ghazaros-pool-audit-20261220-wave114.json)
- [`evals/replay-20261220-wave115.json`](../evals/replay-20261220-wave115.json)
- [`evals/submission-60174454.json`](../evals/submission-60174454.json)
- [`evals/submission-60174474.json`](../evals/submission-60174474.json)
- [`evals/leaderboard-refresh-20261220T1624Z.json`](../evals/leaderboard-refresh-20261220T1624Z.json)
