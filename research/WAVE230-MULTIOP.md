# Wave230 — two-operation shared-helper pilot

## Search gate

On three held-out hard rows, enumerate helper values constructible in two
operations from final live values. Keep only helpers that can feed two
distinct missing targets through one-operation terminals, have a positive
estimated saving, and can be scheduled within the 48-register limit.

## Result

The scan enumerated 128,120, 95,856, and 93,768 distinct two-operation helper
values across the three rows. None supported two distinct missing targets.
There were zero register-feasible positive-saving pairs and zero candidate
trials. Runtime was 41.19 seconds; all baseline rows validated and savings
were zero. Stop this fixed-final-live two-operation construction.

See `evals/wave230-multiop-pilot.json` for the per-row evidence.
