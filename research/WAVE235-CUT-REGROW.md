# Wave235 — pair-specific cut/regrow

This pilot selects two target roots with a measured common dependency cone,
cuts after their last shared ancestor, and rebuilds each target terminal from
the live registers at that cut. Unlike final-state helper scans, the two
terminals can use distinct newly built intermediates.

On the 10 longest rows, 4,929 pairs were considered, 4,839 had a shared cut,
and 16 passed estimated-cost and suffix-register gates. One candidate was
exact-validated; it was one instruction longer than its 259-instruction
baseline. The panel stayed at 2,579 instructions. See
`evals/wave235-cut-regrow.json` and `work/wave234-next-solver/cut-regrow-report.json`.


The expanded audit tried every eligible pair plan across the same top-20 panel.
Ten of 16 candidates exact-validated; all had actual saving −1. Six failed
validation because subtraction at step 203 would produce a nonpositive value;
rows 11–20 had no eligible plans. No strict row win was found.
See `evals/wave235-cut-regrow-expanded.json` and
`work/wave234-next-solver/cut-regrow-expanded-report.json`.
