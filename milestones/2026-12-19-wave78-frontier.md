# Wave78 frontier and submission

- **Source:** refreshed [Sefa HyperWalk program dataset](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988).
- **Strict improvements:** `scored_0206` 141 → 140; `scored_0332` 128 → 126.
- **Merge:** 998 rows retained from wave77; two shorter rows selected from the refreshed dataset.
- **Exact replay:** 1,000/1,000 valid; total **124,210** instructions.
- **Kaggle:** submission `60106699` is COMPLETE at **124,210**.
- **Output SHA-256:** `8a45e96204bdb679614f3c3b98a4b51af079c6b77fb4521093bf548735d7bf6e`.
- **Leaderboard:** `wata` leads at 119,490; gap **4,720**; top 1 not reached.
- **Related negative control:** the Sefa model-guided 15-puzzle, 300-second native pass found zero improvements; see `evals/model-guided-wave78-negative.json`.

Evidence: `evals/live-refresh-20261219-wave78.json`,
`evals/replay-20261219-wave78.json`, `evals/submission-60106699.json`, and
`evals/leaderboard-refresh-20261219T1004Z.json`.
