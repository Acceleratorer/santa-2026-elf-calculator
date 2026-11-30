# Santa 2026 frontier refresh — 2026-11-30 00:52 UTC

## Verified result

The exact local validator replayed twelve complete candidate paths from the newest public dataset and kernel refresh, then merged the six byte-new files with the pinned public pool. The portfolio is valid on all 1,000 scored puzzles at **126,566 instructions**, two below the 126,568 checkpoint.

- Output: `data/processed/frontier-plus-2026-11-30T0052Z.csv`
- Output SHA-256: `7DAB1AE60885BFCAFB04B2F253E152583A4FC16AC865ECAF9517E863B1FF4402`
- Manifest: 373 unique files across 513 candidate paths; 140 duplicate paths are omitted from the build.
- Changed row: `scored_0451` (108 → 106).
- Machine-readable records: [`evals/frontier-refresh-2026-11-30T0052Z.json`](../evals/frontier-refresh-2026-11-30T0052Z.json) and [`evals/public-audit-inputs.json`](../evals/public-audit-inputs.json).

## New sources

The refresh harvested the latest Alex, Asterios, Goodpjw, Hillside, Ishan, and Ozertuu dataset artifacts plus the Goodpjw 126,566 kernel output. All twelve complete paths replayed validly; six were byte-new and six were duplicate paths retained for provenance. Asterios, Goodpjw, Ishan, and Ozertuu independently contain the selected 106-instruction program for `scored_0451`.

## Kaggle result

The candidate was submitted as Kaggle submission **59131504** and returned public score **126,566**. The public leaderboard check at 01:10 UTC remained **123,500**, leaving a 3,066-instruction gap. Top 1 has not been reached.

## Next work

Refresh the public kernel and dataset pool again before the next submission. Use the new row lineage to target independent high-headroom puzzles and preserve displaced programs for crossover. Keep only strict, exact-replay-valid row improvements in the portfolio.
