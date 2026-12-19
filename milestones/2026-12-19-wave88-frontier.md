# Wave88 verified frontier — 2026-12-19

- **Frontier:** exact-valid at **124,203** across all 1,000 scored puzzles.
- **Improvement:** Dennis's public portfolio shortened `scored_0694` from 140 to 139 instructions; all other scanned candidates supplied no strict row improvement.
- **Audit:** 23 unique CSV artifacts (10 kernel outputs, 12 dataset/frontier sources, and the intermediate Wave88 merge); 1 strict exact-valid row update; 0 invalid shorter rows accepted. The Georgy duplicate-ID bank was separately row-audited and supplied no shorter valid row.
- **Submission:** Kaggle **60117862**, COMPLETE at public score **124,203**, matching local replay. Output SHA-256: `6ade98a8393b0a1e6937446bd4716c0473d0faeb39933bc2d4a30bd5e8e48d69`.
- **Leaderboard:** `wata` is first at **119,490**; the verified public gap is **4,713** instructions. Top 1 is not reached.
- **Evidence:** [`evals/live-refresh-20261219-wave88.json`](../evals/live-refresh-20261219-wave88.json), [`evals/live-refresh-20261219-wave88-all.json`](../evals/live-refresh-20261219-wave88-all.json), [`evals/georgy-bank-row-audit-20261219-wave88.json`](../evals/georgy-bank-row-audit-20261219-wave88.json), [`evals/submission-60117862.json`](../evals/submission-60117862.json), and [`evals/leaderboard-refresh-20261219T1444Z.json`](../evals/leaderboard-refresh-20261219T1444Z.json). Raw candidate files are kept under ignored `work/refresh-20261219-live/wave88/`.
- **Next:** explore distinct construction lineages and prioritize high-instruction puzzles; exact-replay every strict candidate reduction before submitting.
