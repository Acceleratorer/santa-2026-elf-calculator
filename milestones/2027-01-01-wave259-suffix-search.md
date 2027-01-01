# Milestone — Wave259 bounded suffix search

- Exact replay remains valid at **123,518** across 1,000 puzzles.
- The only cut-four row with at most 16 live registers had no one-, two-, or
  three-operation completion for its last target.
- Nonlinear bit-vector probes grew in memory and were stopped without a
  candidate; those attempts are not treated as proofs.
- Kaggle submission **60812628** is COMPLETE at **123,518**.
- Cong Lu leads at **117,976**; 5,543 savings are needed to pass.
- Evidence: [`evals/wave259-summary.json`](../evals/wave259-summary.json).

## Next

Try a different search representation for long suffixes, such as target
backward preimages with an exact low-width integer domain on small-value rows.
Keep model and allocator costs visible, cap memory, and require row validation
plus a 1,000-row replay before promoting any candidate.
