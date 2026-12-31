# Wave225 — novel search probes

The newest public refresh and incumbent-seeded searches had saturated the
123,521 frontier, so this wave checked two different search angles.

## Cross-Window exponent scan

The 50 longest rows had five exponent-at-least-four target forms, but each
baseline already multiplied the corresponding available power (16 or 256) by
the cofactor. There were no seeded power-product targets or shared exponent
families. No candidate was constructed and full replay was skipped.
See `evals/wave225-cross-window-audit.json`.

## Staggered block scheduling

Avazaku's [Staggered Blocks in Six Passes](https://www.kaggle.com/code/avazaku/elf-calc-staggered-blocks-in-six-passes)
uses exact 12-write DAG-window ordering with offsets 0, 4, and 8. Applied to the
12 highest-pressure eligible rows, it reduced peak register pressure in six
rows (48→42, 48→47, 48→45, 48→39, 48→43, and 48→46), while instruction lengths
stayed fixed at 2,531 total. The merged portfolio replayed valid at 123,521;
its bytes differ from the incumbent. See
`evals/wave225-staggered-schedule-audit.json`.

The schedule candidate is a useful seed for another synthesis pass because it
creates more register headroom without shortening programs by itself. The
follow-up Triwalk v8 reheat used that schedule as `--init` and the original
frontier as its pool on the six pressure-improved rows. It validated all six,
but stayed at 1,140 instructions (baseline 1,140), so full replay was skipped.
See `evals/wave225-staggered-reheat-audit.json`.

## Next direction

Both baseline-seeded and schedule-seeded Triwalk reheats are now negative.
The next useful work needs new intermediate-value construction or a genuinely
different synthesis basin; simply changing instruction order is not enough.

## Discussion scan

Recent Kaggle discussion threads report failures for local rebuild and pool-
growth beams and recommend changing the construction path after local search
stalls: [thread 773799](https://www.kaggle.com/competitions/santa-2026/discussion/773799),
[thread 774018](https://www.kaggle.com/competitions/santa-2026/discussion/774018).
This wave therefore stopped repeating the same public portfolio merges and
recorded the exact negative gates above.
