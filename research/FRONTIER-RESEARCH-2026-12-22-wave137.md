# 2026-12-22 — Wave137 frontier research

## Verified state

Wave137 lowered the exact-valid frontier from 124,135 to **124,134** when four fresh public outputs shared the same shorter `scored_0900` program (146→145). Full replay passed all 1,000 puzzles; Kaggle submission **60258732** completed at 124,134. The 05:48 UTC leaderboard snapshot had `Isaiah @ Tufa Labs` first at 119,119, a 5,015-instruction gap and 5,016 savings required to pass.

Evidence: [`evals/wave137-summary.json`](../evals/wave137-summary.json), [`evals/wave137-late-kernel-audit.json`](../evals/wave137-late-kernel-audit.json), [`evals/replay-20261222-wave137.json`](../evals/replay-20261222-wave137.json), and [`evals/submission-60258732.json`](../evals/submission-60258732.json).

## Search audit

The earlier 15-row native cut-regrow run used 600 seconds per row and found no strict update from 124,135. The later seedbank/LNS pilot was initially described as running, but the referenced process session was gone and no result TSV or audit existed. The remaining files were only the prepared 15-row `frontier.tsv` and `puzzles.txt` inputs. Wave138 recovered the public warm-start solver source and resumed that panel with checkpointed output; see the Wave138 research record for results.

## Directions

The public frontier had become difficult to improve through repeated portfolio merges. Continue looking for alternate shared intermediates and coordinated register-pressure improvements, rather than assuming another merge will produce broad savings. Fresh solver trajectories are a distinct experiment from the repeated public-row refresh.
