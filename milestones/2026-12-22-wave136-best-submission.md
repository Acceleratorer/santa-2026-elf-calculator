# Wave136 — best verified submission

**Status:** complete at Kaggle; all Wave136 native searches finished without another update.

- Exact-valid portfolio: **124,135** across all 1,000 scored puzzles.
- Improvement: one strict row, saving one instruction from Wave135.
- Kaggle submission: **60256174**, `COMPLETE` at **124,135**.
- Output SHA-256: `b7d98668b1f752ec5fae34993ba210c304ae56ebc9b63482057cec591ce19e1c`.
- Current verified leader: Isaiah @ Tufa Labs at **119,119**; 5,016 behind and 5,017 more savings needed to pass.
- Exact replay: [`evals/replay-20261222-wave136.json`](../evals/replay-20261222-wave136.json).
- Submission record: [`evals/submission-60256174.json`](../evals/submission-60256174.json).
- Full wave summary: [`evals/wave136-summary.json`](../evals/wave136-summary.json).

Gamerd Singhvi's fresh Triwalk kernel supplied the reduction on `scored_0989`
(75→74). A three-file/3,000-row kernel cross-audit reproduced all three
Wave135/136 improvements. The source audit covered six candidate files and
6,000 rows; all accepted rows were valid. A subsequent seven-file/7,000-row
public refresh found no further strict improvements. The full 1,000-row native
pass and rebase found no strict update. The 15-row model-ranked search also
finished without an update after 600 seconds per row. Prize eligibility for reused public
sequences is unresolved.
