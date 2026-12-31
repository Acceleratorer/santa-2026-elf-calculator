# Wave232 — time-resolved helper search

## Method

Search earlier program boundaries for helpers implied by two missing targets.
Require two one-operation target terminals, exact two-operation helper
construction, suffix-safe scratch registers, and positive estimated savings.

## Result

Across three hard rows and nine boundaries, 6,308 helper values were implied
by target-terminal relations. Four could feed two targets and two could be
built in two operations. Both predicted nonpositive savings, so no candidate
was compiled. Runtime was 9.35 seconds; all baseline rows were valid and
savings were zero. See `evals/wave232-early-liveness-pilot.json`.
