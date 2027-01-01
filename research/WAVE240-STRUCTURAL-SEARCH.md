# Wave240 — structural search notes

## Sources

- [Kaggle discussion: “Will the person with the most compute win?”](https://www.kaggle.com/competitions/santa-2026/discussion/763764) argues for fresh search trajectories and targeted register-pressure work rather than polishing the same lineage.
- [Rajan's first-principles notebook](https://www.kaggle.com/code/rajandasguptaml/santa-2026-from-first-principles-272k-222k) supplied a structurally novel portfolio used for the bounded seed experiment.
- [Nozomu's adaptive radix audit](https://www.kaggle.com/code/nozomuk/santa-adaptive-radix-program-audit) compared plain per-target radix constructions on practice puzzles only; it did not publish a scored submission.

## Findings

Rajan's portfolio replayed valid at 221,632. Its top-30 DAGs were structurally
novel relative to the audited alternatives (mean DAG multiset Jaccard distance
0.996599; see `evals/wave240-rajan-structural-diversity.json`), but every row
was longer than the 123,519 frontier. A 30-run whole-DAG LNS experiment improved each Rajan seed by
up to 23 instructions without crossing any incumbent row.

The one-operation early-cut shared-hub search found no helper that could serve
multiple targets. The two-operation version found a few constructible helpers,
but no plan passed the remaining terminal and register-schedule gates. Evidence
is recorded in `evals/wave240-rajan-lns.json` and the two shared-hub reports.

## Next search boundary

The tested hub families did not yield an exact candidate. Future runs need a
different intermediate-value construction or target-order trajectory, and
should keep exact row replay and the 48-register schedule gate before promotion.
