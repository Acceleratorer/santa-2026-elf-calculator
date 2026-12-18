# Wave64 negative control — 2026-12-18

- Audited Akib's new register-analysis output against the wave60 frontier.
- Ran `prune_redundant_target_branches` across all 1,000 frontier programs.
- Both paths supplied **0 strict row updates**; the output remained valid and byte-identical at **124,312 instructions**.
- One Ghazaros worker kernel remained pending; no duplicate Kaggle submission was made.
- Evidence: [`live-refresh-20261219-wave64.json`](../evals/live-refresh-20261219-wave64.json) and [`current-baseline.json`](../evals/current-baseline.json).
