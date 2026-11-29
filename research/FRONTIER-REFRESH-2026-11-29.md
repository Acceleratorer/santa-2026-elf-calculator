# Santa 2026 frontier refresh — 2026-11-29 15:54 UTC

## Verified result

The exact local validator replayed every complete portfolio from this refresh. The union with the pinned public pool is valid on all 1,000 scored puzzles at **126,616 instructions**, 200 below the previous 126,816 frontier.

- Output: `data/processed/frontier-plus-2026-11-29T1554Z.csv`
- Output SHA-256: `248E5BD5C42E3E7E23CB7DBA71F584F102726199E48FAD2DFFE5E8093976AC26`
- Changed rows: 111 puzzles; the largest savings are `scored_0740` (125 → 117), `scored_0939` (215 → 208), `scored_0373` (211 → 205), and `scored_0666` (145 → 139)
- Inputs: 276 unique files across 363 candidate paths; 87 byte-identical paths are retained as provenance only
- Machine-readable records: [`evals/frontier-refresh-2026-11-29T1554Z.json`](../evals/frontier-refresh-2026-11-29T1554Z.json) and [`evals/public-audit-inputs.json`](../evals/public-audit-inputs.json)

## New sources

The refresh added Alex Chilton’s latest Rudolph kernel and dataset output, Goodpjw’s 126,616 Triwalk outputs, Goodpjw’s public frontier dataset, Avazaku’s live-range compactor, Hillside’s open frontier, Ishan’s updated dataset, Yusuke’s frontier submission, and ZhuRunda’s audit output. Every complete CSV passed the exact local validator before it entered the merge.

## Kaggle result

The candidate was submitted with the Kaggle CLI as submission `59112767` and returned public score **126,616**. The public leaderboard snapshot at 16:37 UTC remained **123,648**, so the verified local gap is 2,968 instructions. This checkpoint is not top 1.

## Next work

Keep the 126,616 portfolio as the reproducible baseline. Search for new intermediate values and target schedules on the highest-headroom puzzles, and continue harvesting public complements before each submission.
