# Wave228 — public refresh

Kaggle CLI downloaded the public outputs from Goodpjw's
[`Santa 2026 | Gap-Guided GPU Rebuild | LB 123,519`](https://www.kaggle.com/code/goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-123-519)
kernel. No notebook source was copied. The two output CSVs were audited against
the exact-valid 123,521 frontier.

`submission.csv` supplied two strict row updates: `scored_0441` went from 156
to 155 instructions and `scored_0621` went from 155 to 154. Both candidate
files had 1,000 valid puzzle IDs; all inspected candidate rows were valid.
The merged result passed full exact replay at 123,519 and was submitted as
Kaggle **60785657**, COMPLETE at the same public score.

The artifact hashes, frontier lineage, replay result, and leaderboard gap are
recorded in `evals/wave228-public-refresh-audit.json`,
`evals/submission-60785657.json`, and
`evals/leaderboard-refresh-20261231T2052Z.json`.
