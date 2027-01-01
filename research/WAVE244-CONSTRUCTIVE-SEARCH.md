# Wave244 constructive search notes

## Public delta

The 04:15 UTC Kaggle delta refresh and 04:43 UTC status check produced six
completed CSVs. Five replayed valid at 123,519; Borui's replayed at 123,907.
None had a row shorter than the current frontier. Dennis, Ozertuu, and Alex
had 281, 260, and 175 different equal-length programs, respectively. Their
pulled kernel metadata lacked a license field, so these outputs were not used
as candidate seeds. Navneet Beam+Dictionary and Ghazaros Best Public Approach
was still RUNNING with no output available at the last check. Ghazaros's new
output was byte-identical to its Wave238 exact-audited output.

## Constructive target-order pilot

The Apache-2.0 `robsartin/elf-abacus` chain solver was used at pinned commit
`dce34389f5e83573b699d167a234d323cacab560`. On the 20 longest incumbent rows,
the run compared two random pool seeds with canonical and seeded-shuffled
target order. Each of the four per-row seed/order variants tried pool size 16,
then pool size 24 only if the first call returned no program; pool size was a
sequential fallback, not an independent Cartesian dimension. The solver used
depth 2, 3-term tails, no pair search, four workers, and a 25-second per-task
timeout. Seventy-three attempts returned no complete program and seven timed
out. No candidate reached exact replay;
the unchanged full portfolio replayed valid at 123,519.

## Next search boundary

The run changed the requested pool seeds and target order but did not produce
programs to compare. A useful follow-up needs a constructive method that emits
complete programs within a bounded budget. Compare its intermediate-value sets
and cross-target reuse on a held-out panel before scaling to the full dataset.

Evidence: `evals/wave243-public-delta.json`,
`evals/wave244-chain-target-order.json`, and the runner/provenance files under
ignored `work/wave244-chain-target-order/`.
