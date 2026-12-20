# M68 — Refresh public kernel outputs and submit the best frontier · complete

- Wave96 audited 13 unique outputs from 11 fresh public kernel lineages and accepted 17 strict exact-valid row reductions, reaching **124,180** instructions.
- Wave97 checked six newer outputs and found no further row savings. Two other public kernels were still running at the status check.
- Exact replay passed all 1,000 puzzles. Kaggle submission **60155747** is COMPLETE at **124,180**, matching the replay and SHA-256 `05f04585a89117d9a18d33acbfbac60f92e08ceb8e21da41a3ff1e6045e1877c`.
- The current CLI leader `wata` is at **119,366**, leaving a **4,814-instruction** gap. Top 1 is not reached.
- Evidence: the Wave96 refresh/replay/submission and Wave97 audit/leaderboard records in `evals/`.

### Next direction

- Recheck the two running public kernels when they finish and replay any strictly shorter rows.
- Continue searching new public lineages and materially different synthesis states; at least **4,815** instructions must be removed to strictly pass the current leader.
