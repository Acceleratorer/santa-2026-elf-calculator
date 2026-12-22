# Wave134 — best verified submission

**Status:** complete at Kaggle; broader native search is still running.

- Exact-valid portfolio: **124,139** across all 1,000 scored puzzles.
- Improvements: six strict rows, saving six instructions from Wave133.
- Kaggle submission: **60254003**, `COMPLETE` at **124,139**.
- Output SHA-256: `b96c0c13636c357aa70893d5cad1a53a437de0fe620c690161ef1294d1c9d69a`.
- Current verified leader snapshot: Isaiah @ Tufa Labs at **119,119**; 5,020 behind and 5,021 more savings needed to pass.
- Exact replay: [`evals/replay-20261222-wave134.json`](../evals/replay-20261222-wave134.json).
- Submission record: [`evals/submission-60254003.json`](../evals/submission-60254003.json).
- Full wave summary: [`evals/wave134-summary.json`](../evals/wave134-summary.json).

The improvements came from Alex Rudolph's refreshed programs (five rows) and
Goodpjw's DAG-LNS portfolio (one row). Two bounded native cut-regrow passes and
the local exact peephole compactor supplied no further improvements. A broader
1,000-row native cut-regrow pass is running against the 124,139 frontier.

Prize eligibility for reused public instruction sequences remains unresolved.
