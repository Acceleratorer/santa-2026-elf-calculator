# Wave137 — best verified submission

**Status:** complete at Kaggle; the separate seedbank/LNS pilot also completed with no update.

- Exact-valid portfolio: **124,134** across all 1,000 scored puzzles.
- Improvement: `scored_0900` shortened from 146 to 145 instructions.
- Kaggle submission: **60258732**, `COMPLETE` at **124,134**.
- Output SHA-256: `9c4cc4e297998cddd8590b399969dafcc5eeae4769106555168f41a36420451e`.
- Leader at the 05:48 UTC snapshot: Isaiah @ Tufa Labs at **119,119**; gap **5,015**, with **5,016** further savings needed to pass.
- Exact replay: [`evals/replay-20261222-wave137.json`](../evals/replay-20261222-wave137.json).
- Submission record: [`evals/submission-60258732.json`](../evals/submission-60258732.json).
- Full wave summary: [`evals/wave137-summary.json`](../evals/wave137-summary.json).

Fourteen fresh public portfolio CSVs were audited across the early and late
refreshes. Five late outputs independently contained the one-step `scored_0900`
reduction; only two distinct 145-instruction row programs were present. All
accepted rows passed exact validation. The 15-row, 600-second native cut-regrow
search completed with no update. The Sidhaarth Shree seedbank/LNS search also
completed across 15 rows in 1,067.9 seconds, with no strict updates; see
[`evals/wave138-seedbank-lns-pilot.json`](../evals/wave138-seedbank-lns-pilot.json).
Prize eligibility for reused public sequences remains unresolved.
