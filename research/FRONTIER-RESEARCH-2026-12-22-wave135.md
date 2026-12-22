# 2026-12-22 — Wave135 public frontier and current gap

## Verified score

Wave135 is **124,136** across 1,000 exact-valid puzzles. The core audit of 60
unique program CSVs and 27,843 rows, plus expanded 62-file/29,843-row and
64-file/31,843-row audits, found two strict updates over 124,139. A separate
16-file/16,000-row kernel refresh independently reproduced those same updates:

- `scored_0257`: 170→168 from Alex Rudolph's refreshed programs.
- `scored_0860`: 128→127 from Sefa HYPERWALK's `best_programs.csv`.

Full replay passed and Kaggle submission **60255258** completed at 124,136.
The output SHA-256 is
`3d8f28781bed4540457b2f0ec549fdfab6c4d8de6fbf2c31792f46db96e45634`.
Audit evidence: `evals/wave134-latest-public-audit.json`.

## Leaderboard gap

Kaggle CLI at 04:19 UTC showed `Isaiah @ Tufa Labs` first at **119,119**. The
current gap is **5,017** instructions; at least **5,018** more must be saved to
pass. The latest submission is not at top 1.

## Search in progress

A native cut-regrow pass is searching all 1,000 rows for 30 seconds per row
with 12 workers. It started from 124,139; rebase the resulting candidate
against 124,136 and replay all 1,000 puzzles before accepting or submitting
any row. Do not reuse the earlier bounded results as evidence of a new update:
both 120×120-second and 160×60-second runs produced zero improvements.

The Wave134 refreshed-public audit found two rows after its initial harvest,
so future work should refresh new dataset or kernel versions and exact-audit
their program bytes before spending more time on the same search neighborhood.
Leader artifact availability remains unconfirmed; the current best public
submission belongs to Isaiah @ Tufa Labs.
