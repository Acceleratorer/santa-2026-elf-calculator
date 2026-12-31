# Wave229 — multi-output helper feasibility

## Pilot

For three held-out hard rows, derive candidate helper values from relations
among target pairs and triples. Keep a helper only if it is buildable in one
operation from a final live register and can serve at least two missing
targets. This gate tests whether a shared node exists before paying for DAG
construction or exact row trials.

## Result and stop condition

The rows exposed 9,575–11,610 distinct relation helpers, but only 18–160 were
buildable in one operation and none supported two targets. There were zero
candidate trials and zero savings. Runtime was 0.387 seconds. Do not broaden
the same helper search by increasing its candidate cap; a next construction
method must create new intermediate values earlier in the program.

See `evals/wave229-multioutput-pilot.json` for the row-level counts.
