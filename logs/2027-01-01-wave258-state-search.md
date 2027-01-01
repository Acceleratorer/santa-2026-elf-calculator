# Wave258 — bounded-state search

Wave258 tested a different search representation on five long rows outside
the Wave254 and Wave255 panels. Each state retained concrete 48-register
contents and a covered-target mask. The search left four targets at each cut,
generated dynamic helper values through up to two backward-preimage layers,
and used beam width 120 with a 14-instruction depth cap.

The 180.664-second pilot found no goal state or strict row update. Three rows
hit their 42-second per-row cap. The candidate exact-replayed valid at
**123,518** and had the same SHA-256 as the current frontier. No submission
candidate resulted.

Evidence: [evaluation](../evals/wave258-state-search.json) and ignored scratch
under `work/wave258-state-search/`.
