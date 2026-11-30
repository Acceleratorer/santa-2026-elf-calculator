# Santa 2026 frontier refresh — 2026-11-30 00:10 UTC

## Verified result

The exact local validator replayed four newly published complete kernel outputs and the pinned public pool. The merged portfolio is valid on all 1,000 scored puzzles at **126,568 instructions**, four below the 126,572 checkpoint.

- Output: `data/processed/frontier-plus-2026-11-30T0010Z.csv`
- Output SHA-256: `3B923115CCC9B649CE6950865ECCD1BDCDA600F629CB7C4DD03ED32FB9A2ACE3`
- Manifest: 367 unique files across 501 candidate paths; 134 duplicate paths are omitted from the build.
- Changed rows: `scored_0373` (205 → 204), `scored_0379` (104 → 103), and `scored_0734` (134 → 132).
- Machine-readable records: [`evals/frontier-refresh-2026-11-30T0010Z.json`](../evals/frontier-refresh-2026-11-30T0010Z.json) and [`evals/public-audit-inputs.json`](../evals/public-audit-inputs.json).

## New sources

The refresh harvested complete outputs from the newest Asterios, Alex, Goodpjw, and Ozertuu kernels. All four were validator-valid. Goodpjw's regular and live-merge outputs and Ozertuu's output replayed at 126,568; Alex's output replayed at 126,570. Goodpjw supplied the selected improvements for `scored_0373` and `scored_0734`; Alex supplied the selected tie winner for `scored_0379`.

## Kaggle result

The candidate was submitted as Kaggle submission **59130036** and returned public score **126,568**. The public leaderboard check at 00:22 UTC remained **123,500**, leaving a 3,068-instruction gap. Top 1 has not been reached.

## Next work

Refresh the public kernel and dataset pool again before the next submission. Target independent high-headroom puzzles and preserve displaced lineages for crossover. Keep only strict, exact-replay-valid row improvements in the portfolio.
