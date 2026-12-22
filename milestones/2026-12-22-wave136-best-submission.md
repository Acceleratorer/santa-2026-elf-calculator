# Wave136 — best verified submission

**Status:** complete at Kaggle; broad native search is still running.

- Exact-valid portfolio: **124,135** across all 1,000 scored puzzles.
- Improvement: one strict row, saving one instruction from Wave135.
- Kaggle submission: **60256174**, `COMPLETE` at **124,135**.
- Output SHA-256: `b7d98668b1f752ec5fae34993ba210c304ae56ebc9b63482057cec591ce19e1c`.
- Current verified leader: Isaiah @ Tufa Labs at **119,119**; 5,016 behind and 5,017 more savings needed to pass.
- Exact replay: [`evals/replay-20261222-wave136.json`](../evals/replay-20261222-wave136.json).
- Submission record: [`evals/submission-60256174.json`](../evals/submission-60256174.json).
- Full wave summary: [`evals/wave136-summary.json`](../evals/wave136-summary.json).

Gamerd Singhvi's fresh Triwalk kernel supplied the reduction on `scored_0989`
(75→74). The source audit covered six candidate files and 6,000 rows; all
accepted rows were valid. A subsequent seven-file/7,000-row public refresh
found no further strict improvements. Rebase the in-flight native search against 124,135
before accepting any output. Prize eligibility for reused public sequences is
unresolved.
