# 2026-12-22 — Wave136 frontier and leader search

## Verified score

Wave136 is **124,135** across 1,000 exact-valid puzzles. Gamerd Singhvi's fresh
Triwalk kernel shortened `scored_0989` from 75 to 74 instructions. The
six-file/6,000-row follow-up audit found no invalid shorter programs. Full
replay passed; Kaggle submission **60256174** completed at 124,135.
The subsequent seven-file/7,000-row public refresh found no strict update.
An expanded three-file/3,000-row kernel audit reproduced the three
Wave135/136 row reductions from 124,139.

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

The two public Santa models are older difficulty predictors, not program
portfolios: [Sefa's complexity predictor](https://www.kaggle.com/models/sefacicek46/santa-2026-elf-calculator-complexity-predictor)
(model 797606; updated Dec 1) and
[SansTVQX's difficulty model](https://www.kaggle.com/models/sanstvqx/elf-difficulty-model)
(model 799162; updated Dec 5). Sefa's residual estimates nominate
`scored_0876`, `scored_0692`, `scored_0079`, `scored_0501`, `scored_0304`,
`scored_0118`, `scored_0089`, `scored_0795`, `scored_0037`, `scored_0179`,
`scored_0573`, `scored_0610`, `scored_0740`, and `scored_0505` as search
priorities. These are heuristic rankings, not proven headroom. A 15-row
600-second-per-row native search over that panel is running.

The refreshed
[Tuncay lengths dataset](https://www.kaggle.com/datasets/tuncaymamedov/santa-2026-lengths-tuncaymamedov)
(updated 04:46 UTC) contains `id,length` only. Its portfolio total is 124,155,
and none of its lengths beats the 124,135 local rows.

## Search in progress

A native cut-regrow run over all 1,000 rows for 30 seconds each has completed
with no strict update from 124,139; its rebase against 124,135 is pending. A
focused 15-row run uses 600 seconds per row, 12 workers, and the model-ranked
residual IDs above. Fresh public kernels have produced occasional one-to-three
instruction reductions; recent refreshed outputs then plateaued at 124,135.
Future refreshes need new output bytes rather than repeated byte-identical CSVs.
