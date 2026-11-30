# Santa 2026 frontier refresh — 2026-11-30 02:03 UTC

## Verified result

The exact local validator replayed ten complete candidate paths from the newest public dataset and kernel refresh, then merged the seven byte-new files with the pinned public pool. The portfolio is valid on all 1,000 scored puzzles at **125,303 instructions**, saving 1,263 instructions from the 126,566 checkpoint.

- Output: `data/processed/frontier-plus-2026-11-30T0203Z.csv`
- Output SHA-256: `B663CE340DF92599F516D45FB4E880BCD76D1670DDD1781DB0A69D5E14DF6A6B`
- Manifest: 380 unique files across 523 candidate paths; 143 duplicate paths are omitted from the build.
- Changed rows: 345 puzzles, with exact deltas in [`evals/frontier-refresh-2026-11-30T0203Z.json`](../evals/frontier-refresh-2026-11-30T0203Z.json).
- Machine-readable input audit: [`evals/public-audit-inputs.json`](../evals/public-audit-inputs.json).

## New sources

Alex Chilton, Ozertuu, and Su-YongAn independently published complete 125,303 portfolios. ByteTraveller and Georgy Mamarin supplied additional 126,566 variants. Every complete candidate replayed validly; the merge retained only strict shortest programs.

## Kaggle result

The candidate was submitted as Kaggle submission **59134871** and returned public score **125,303**. The public leaderboard check at 02:54 UTC remained **123,500**, leaving a 1,803-instruction gap. Top 1 has not been reached.

## Next work

Use the 125,303 row lineage to identify the remaining 1,803-instruction gap. Search the public 125,303 sources for independently different rows, then target the largest remaining headroom puzzles with new intermediate values. Keep only strict, exact-replay-valid improvements.
