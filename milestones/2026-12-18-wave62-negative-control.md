# Wave62 negative control — 2026-12-18

- Audited eight SHA-256-unique public candidate outputs against the wave60 frontier.
- Ran `elfopt-goodpjw16.exe` over the 250 longest rows for 15 seconds per puzzle with eight workers.
- Both paths supplied **0 strict row updates**; all accepted rows were valid and the output stayed byte-identical at **124,312 instructions**.
- No duplicate Kaggle submission was made.
- Evidence: [`live-refresh-20261219-wave62.json`](../evals/live-refresh-20261219-wave62.json) and [`current-baseline.json`](../evals/current-baseline.json).
