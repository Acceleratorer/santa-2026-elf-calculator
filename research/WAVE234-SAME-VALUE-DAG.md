# Wave234 — same-value DAG rewrites

The pilot tested whether replacing an instruction with another live operand
pair that computes the same value could reduce that instruction's dependency
cone and expose dead work for exact pruning.

Across the 20 longest frontier rows, the search enumerated 3,382 exact-value
forms. Twenty-four produced smaller ancestor cones and were replayed. All 24
were valid, but the panel remained at 5,093 instructions. Stop this direct
rewrite recipe unless a new construction or cross-target sharing signal
changes the acceptance gate.

See `evals/wave234-same-value-dag-rewrite.json` for counts and artifact paths.
