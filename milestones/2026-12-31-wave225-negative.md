# Wave225 — fresh refresh and Triwalk reheat

- **Held:** exact-valid frontier 123,521 across 1,000 puzzles; SHA-256 `dd92205e307ac095e2b88e9955733d9513c4bb6b0e89157cb54b9ebc332cb2ea`.
- **Submitted best:** Kaggle submission 60779159 is COMPLETE at 123,521.
- **Public refresh:** four datasets (4,000 rows) and 11 kernel outputs (eight unique CSVs; 8,000 unique rows) yielded zero strict updates. All available rows validated.
- **Local search:** Triwalk v8 checked the 32 longest rows (992 targets), 30 seconds per row, four workers. All candidates were valid; 0 strict updates; full replay matched the baseline hash.
- **New path probes:** Cross-Window found no reusable exponent family in the 50 longest rows. Staggered block ordering lowered register peaks on six of 12 rows but saved 0 instructions; the merged file stayed valid at 123,521.
- **Schedule-seeded reheat:** Triwalk v8 checked those six lower-pressure rows for 60 seconds each. All were valid, 1,140→1,140 instructions, and 0 strict updates; full replay was skipped by the gate.
- **Live target:** Cong Lu at 118,087; gap 5,434. Top 1 has not been reached.
- **Evidence:** `evals/wave225-public-refresh-audit.json`, `evals/wave225-triwalk-v8-audit.json`, `evals/wave225-cross-window-audit.json`, `evals/wave225-staggered-schedule-audit.json`, `evals/wave225-staggered-reheat-audit.json`, and `logs/2026-12-31-wave225.md`.
- **Next:** search for new intermediate-value construction or a different synthesis basin; rescore and submit only after full exact replay.
