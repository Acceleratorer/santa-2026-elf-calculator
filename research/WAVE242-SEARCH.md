# Wave242 search notes

## Results

The frontier is still 123,519 instructions over 1,000 puzzles. Four local seeds
covered the full set; a deeper 120-second native pass covered the 100 longest
rows. Neither produced a strict row improvement. A separate span-contraction
search covered 80 long rows, replacing windows of 3–8 instructions with one or
two exact operations from the pre-window register snapshot; it also found no
shorter row.

Tony Meta-Port's completed Kaggle kernel output is available at
[Santa 2026 winning Meta-Port](https://www.kaggle.com/code/tonymonyte/santa-2026-the-elf-calculator-winning-meta-port).
Its submission replayed valid at 123,521, with 998 rows tied and two rows one
instruction longer than the frontier.

The six user-supplied `scored_0051` variants produce the same 258-operation
target-closure DAG. A memoized DFS and a width-2,000, branch-32 scheduling beam
did not find a 48-register ordering; the beam exhausted at depth 93. This is a
bounded heuristic result, not an infeasibility proof.

## Next search boundary

These audits did not reveal a better portfolio. The next useful experiments
should change the synthesis lineage or target ordering, rather than spend more
time on the same local row transformations. Continue to use exact validation,
register scheduling, and full-portfolio replay as promotion gates. The current
leaderboard snapshot and all wave results are recorded in `evals/`.
