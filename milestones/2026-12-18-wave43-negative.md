## 2026-12-18 wave43 — Cosmorin negative audit and verified resubmission

- Pulled and decoded Cosmorin's public notebook payload without changing the source notebook.
- Wave42's Jtheyogi HyperWalk 100×60-second control was exact-valid at **124,323** with zero strict updates; see `evals/live-refresh-20261218-wave42.json`.
- Exact replay of the embedded `submission.csv` passed **1,000/1,000** puzzles at **124,424** instructions.
- Harvest audit against wave38 frontier **124,323** found **0 strict updates**, **0 invalid candidate rows**, and preserved the frontier byte-for-byte.
- Submitted the authorized best known portfolio as Kaggle **60042238**; status **COMPLETE**, public score **124,323**.
- Fresh public leader remains `wata` at **119,533**; verified gap **4,790** and top 1 remains unreached.

Evidence: `evals/live-refresh-20261218-wave43.json`, `evals/leaderboard-refresh-20261218T0420Z.json`, `evals/current-baseline.json`.
