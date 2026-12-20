# M67 — Refresh public artifacts, submit the best verified frontier · complete

- Wave95 audited six unique public CSV artifacts and found one strict exact-valid reduction: `scored_0934` (132→131), reaching **124,198** instructions.
- The five-row native follow-up found no additional savings; its output was byte-identical to the verified frontier.
- Exact replay passed all 1,000 puzzles. Kaggle submission **60129745** is COMPLETE at **124,198**, matching replay and SHA-256 `85aac69a64d4e1535cc589c36756b4036f26dc2429b5e89aa428bf9ac29d051f`.
- The live CLI leader `wata` is at **119,366**, leaving a **4,832-instruction** gap. Top 1 is not reached.
- Evidence: `evals/live-refresh-20261220-wave95.json`, `evals/native-optimizer-20261220-wave95.json`, `evals/replay-20261220-wave95.json`, `evals/submission-60129745.json`, and `evals/leaderboard-refresh-20261220T0739Z.json`.

### Next direction

- Search newly published portfolios and materially different synthesis states; Waves92–95 show that unchanged constructors and bounded local search are unlikely to erase the remaining 4,832-instruction gap.
- Keep the active top-1 goal open. Replay every accepted row and submit only the best exact-valid portfolio.
