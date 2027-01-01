# Milestone — Wave258 bounded-state search

- Five non-overlapping long rows; four targets left at each cut.
- Dynamic two-layer preimage helpers with concrete 48-register state,
  covered-target masks, beam 120, and depth 14.
- Runtime 180.664 seconds; three rows hit the 42-second cap; zero goal states
  and zero strict row updates.
- Candidate replayed valid at **123,518** with the current frontier hash.
- Evidence: [`evals/wave258-state-search.json`](../evals/wave258-state-search.json).
