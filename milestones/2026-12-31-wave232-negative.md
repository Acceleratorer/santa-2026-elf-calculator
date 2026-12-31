# Milestone — Wave232 time-resolved helper search

- **Frontier:** unchanged at 123,519; top 1 remains 118,087.
- **Method:** scan earlier DAG boundaries for two-operation shared helpers
  with suffix-safe destinations and two one-operation target terminals.
- **Result:** 6,308 helper values yielded four two-target relations and two
  two-operation constructions. Both predicted nonpositive savings, so no
  candidate trials ran. Runtime was 9.35 seconds.
- **Decision:** stop this target-terminal/helper recipe at the savings gate.
- **Evidence:** `evals/wave232-early-liveness-pilot.json` and
  `logs/2026-12-31-wave232.md`.
