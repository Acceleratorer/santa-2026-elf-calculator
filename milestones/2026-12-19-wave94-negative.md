# Wave94 — best resubmitted at 124,199

- **Result:** The MIT-licensed Triwalk pilot completed 80/80 rows under the debug build but found **0 strict improvements**; all 80 candidates tied the incumbent length.
- **Build note:** Optimized MinGW `-O2` and `-O3` builds reproducibly crashed in `rebuild_single_target`. The sanitizer runtime is unavailable in this toolchain. Keep this port gated until a supported Linux build or a root-cause fix is verified.
- **Frontier:** Exact-valid at **124,199** across 1,000 puzzles; SHA-256 `0e0a39c780c469288363c73372529a2a5f141476337c5efe9694790d3af7afc8`.
- **Submission:** Kaggle **60128561** is COMPLETE at **124,199**, matching exact replay.
- **Leader:** `wata` at **119,490**; gap **4,709**. Top 1 is not reached.
- **Evidence:** [`evals/triwalk-pilot-20261219-wave94.json`](../evals/triwalk-pilot-20261219-wave94.json), [`evals/replay-20261219-wave94.json`](../evals/replay-20261219-wave94.json), [`evals/submission-60128561.json`](../evals/submission-60128561.json), and [`evals/leaderboard-refresh-20261219T1916Z.json`](../evals/leaderboard-refresh-20261219T1916Z.json).
- **Next:** Reproduce Triwalk under Linux before another full run; seek genuinely new value-generation and shared-subgraph construction paths.
