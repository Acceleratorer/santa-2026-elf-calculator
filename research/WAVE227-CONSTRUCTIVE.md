# Wave227 — fixed-width binary basis

## Method

Independently build a shared binary basis, then represent each target as
fixed-width chunks. The pilot tested widths 16, 20, and 24 on the 30 longest
rows in the 123,521 frontier. The inspected Kaggle notebook had no license
metadata; its source was not retained.

## Result

All 90 generated rows passed exact row validation and the per-cell size gate.
Candidate totals were 30,547, 29,703, and 29,823 instructions, compared with
7,526 incumbent instructions on the panel. No candidate was strictly shorter,
so full replay was skipped. This direction is closed at the tested recipe.

## Next experiment

Try multi-output relation mining: derive candidate helper values from pairs of
targets (common factors, exact quotients, sums, differences, and halves), then
keep a helper only when the estimated DAG cost indicates it can reduce at
least two target paths. Gate on register feasibility and exact row validation.

See `evals/wave227-constructive-pilot.json` for the measurements.
