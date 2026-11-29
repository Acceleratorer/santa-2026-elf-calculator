# Santa 2026 frontier refresh — 2026-11-29 17:41 UTC

## Verified result

The exact local validator replayed every complete portfolio from the 17:12, 17:34, and 17:41 UTC retrieval waves. The union with the pinned public pool is valid on all 1,000 scored puzzles at **126,601 instructions**, 15 below the 126,616 frontier.

- Output: `data/processed/frontier-plus-2026-11-29T1741Z.csv`
- Output SHA-256: `5AB9450EADD4B1AC84C3A77F5EF0CAA6324BA5CC4E567FFA64D2D2C0FA797BDF`
- Inputs: 310 unique files across 418 candidate paths; 108 byte-identical paths are retained as provenance only.
- Changed rows: nine puzzles. Largest savings: `scored_0804` (105 → 101), `scored_0833` (108 → 105), and `scored_0020` (235 → 233).
- Machine-readable records: [`evals/frontier-refresh-2026-11-29T1741Z.json`](../evals/frontier-refresh-2026-11-29T1741Z.json) and [`evals/public-audit-inputs.json`](../evals/public-audit-inputs.json).

## New sources

The refresh harvested the latest Ozertuu and Goodpjw 126,601 kernel outputs plus updated public datasets from Alex Chilton, Ishan Karnick, Ozertuu, Goodpjw, Asterios Panoras, Yusuke Togashi, Hillside Collective, Sefa Çiçek, Georgy Mamarin, Jtheyogi, Evgen Dvorkin, and Viktor Barbarich. The complete candidate list and source hashes are recorded in the manifest. Every complete CSV passed the exact local validator before selection.

## Native search

The Windows-safe native runner tested Goodpjw's Apache-2.0 `elfopt.exe` and `triwalk.exe` on the 100 longest programs for 12 seconds per puzzle. Both runs produced zero strict improvements and remained valid at 126,601; their records are in the refresh JSON.

## Kaggle result

The candidate was submitted with the Kaggle CLI as submission **59116559** and returned public score **126,601**. The public leaderboard snapshot at 17:41 UTC remained **123,648**, leaving a 2,953-instruction gap. This checkpoint is not top 1.

## Next work

Target the nine changed puzzles and the highest-headroom families with new intermediate values and target orders. Keep the two-lineage CP-SAT stop condition, preserve displaced lineages for crossover, and continue harvesting fresh public complements before each submission.
