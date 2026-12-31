# Wave236 — single-target prefix resynthesis

The pilot tried two prefix cut fractions on the 10 longest rows, then searched
for a replacement target expression of at most three new instructions from
live values at the cut. It required a removable private cone, enough distinct
live values, a suffix-safe scratch register, and predicted positive savings.

It scanned 459 eligible cuts but produced no expression specs. No exact trial
or strict row win occurred; the panel stayed at 2,579 instructions. See
`evals/wave236-single-target-resynthesis.json` and
`work/wave236-single-target-resynthesis/`.
