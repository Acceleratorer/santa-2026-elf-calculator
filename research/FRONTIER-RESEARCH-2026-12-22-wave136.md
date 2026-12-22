# 2026-12-22 — Wave136 frontier and leader search

## Verified score

Wave136 is **124,135** across 1,000 exact-valid puzzles. Gamerd Singhvi's fresh
Triwalk kernel shortened `scored_0989` from 75 to 74 instructions. The
six-file/6,000-row follow-up audit found no invalid shorter programs. Full
replay passed; Kaggle submission **60256174** completed at 124,135.
The subsequent seven-file/7,000-row public refresh found no strict update.

SHA-256:
`b7d98668b1f752ec5fae34993ba210c304ae56ebc9b63482057cec591ce19e1c`.
Evidence: `evals/wave135-followup-audit.json`,
`evals/replay-20261222-wave136.json`, and `evals/submission-60256174.json`.

## Leaderboard gap

Kaggle CLI at 04:40 UTC showed `Isaiah @ Tufa Labs` first at **119,119**. The
current gap is **5,016** instructions; at least **5,017** more must be saved to
pass. Top 1 is not reached.

## Leader artifact search

The [Kaggle profile for `pressman1`](https://www.kaggle.com/pressman1) is named
Isaiah Pressman/IsaiahP and lists Tufa Labs in its bio. This likely matches the
leaderboard team, but the CLI does not expose a team roster, so the match is
unconfirmed. CLI listing queries for kernels, datasets, and models under that
handle returned `Not found`, `No datasets found`, and `No models found`. The
profile page lists Code and Datasets, so this is not proof that there are no
public artifacts; it means the queried listing endpoints did not surface a
Santa solver artifact.

## Search in progress

A native cut-regrow run is still searching all 1,000 rows for 30 seconds per
row with 12 workers. It started from 124,139; rebase the output against 124,135
and replay all 1,000 puzzles before accepting any rows. Fresh public kernels
have produced occasional one-to-three instruction reductions; recent refreshed
outputs then plateaued at 124,135. Future refreshes need new output bytes rather
than repeated byte-identical CSVs.
