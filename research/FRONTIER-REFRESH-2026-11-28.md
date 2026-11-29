# Santa 2026 frontier refresh — 2026-11-28 19:13 UTC

## Verified result

The exact local validator replayed every complete portfolio from this refresh. The union with the pinned public pool is valid on all 1,000 scored puzzles at **126,816 instructions**, three below the previous 126,819 frontier.

- Output: `data/processed/frontier-plus-2026-11-28T1913Z.csv`
- Output SHA-256: `C2DD694CFBC96A4A66E05DA485DCFF28CA6F1949579D7EA232AA7DA85ABC0C92`
- Changed rows: `scored_0329` (113 → 111) and `scored_0967` (97 → 96)
- Inputs: 266 unique files across 346 candidate paths; 80 byte-identical paths are retained as provenance only
- Machine-readable records: [`evals/frontier-refresh-2026-11-28T1913Z.json`](../evals/frontier-refresh-2026-11-28T1913Z.json) and [`evals/public-audit-inputs.json`](../evals/public-audit-inputs.json)

## New sources

The refresh added Goodpjw’s Triwalk live-annealing output, Ishan Karnick’s matching frontier output, the Goodpjw public frontier dataset, four Kindasomethin checkpoint portfolios, OpPrime’s public merge, and Viktor Barbarich’s value-graph output. Every complete CSV passed the exact local validator before it entered the merge.

## Kaggle result

The candidate was submitted with the Kaggle CLI as submission `59066772` and returned public score **126,816**. The public leaderboard snapshot at 19:22 UTC remained **123,648**, so the verified local gap is 3,168 instructions. This checkpoint is not top 1.

## Next work

Keep the 126,816 portfolio as the reproducible baseline. Search for new intermediate values and target schedules on the high-headroom puzzles, promote only strict validator-confirmed savings, and refresh Kaggle inputs before the next submission.
