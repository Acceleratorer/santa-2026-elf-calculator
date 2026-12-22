# Wave135 — best verified submission

**Status:** complete at Kaggle; broad native search is still running.

- Exact-valid portfolio: **124,136** across all 1,000 scored puzzles.
- Improvements: two strict rows, saving three instructions from Wave134.
- Kaggle submission: **60255258**, `COMPLETE` at **124,136**.
- Output SHA-256: `3d8f28781bed4540457b2f0ec549fdfab6c4d8de6fbf2c31792f46db96e45634`.
- Current verified leader: Isaiah @ Tufa Labs at **119,119**; 5,017 behind and 5,018 more savings needed to pass.
- Exact replay: [`evals/replay-20261222-wave135.json`](../evals/replay-20261222-wave135.json).
- Submission record: [`evals/submission-60255258.json`](../evals/submission-60255258.json).
- Full wave summary: [`evals/wave135-summary.json`](../evals/wave135-summary.json).

The core refresh covered 11 public datasets and 60 unique program CSVs
(27,843 rows); the expanded kernel audit covered 62 unique files and 29,843
rows, and the latest refresh covered 64 unique files and 31,843 rows. Alex
Rudolph's programs shortened `scored_0257` from 170 to 168
instructions; Sefa HYPERWALK shortened `scored_0860` from 128 to 127. All
1,000 merged programs replayed valid. A separate 16-file/16,000-row kernel
refresh independently reproduced the same two updates.

A 1,000-puzzle native cut-regrow search is still running against the preceding
124,139 frontier; audit its output against 124,136 before merging any rows.
Prize eligibility for reused public instruction sequences remains unresolved.
