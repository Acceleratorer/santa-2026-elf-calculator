# Wave234 — exact target-root cover

The pilot replaced the current greedy selection of existing target-root
ancestor closures with a branch-and-bound search for their minimum union.
Across the 20 longest rows, 513 search nodes were visited and all 20 resulting
programs exact-validated. The panel stayed at 5,093 instructions, with zero
strict row wins.

This closes the direct search over existing duplicate roots for this panel.
See `evals/wave234-root-cover-search.json` and
`work/wave234-next-solver/root-cover-report.json`.
