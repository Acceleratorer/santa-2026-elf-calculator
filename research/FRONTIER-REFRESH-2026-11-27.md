# Santa 2026 frontier refresh — 2026-11-27

Checked at **11:23 UTC** with the Kaggle CLI. The official competition scores the sum of instructions across 1,000 puzzles; lower is better ([competition code and rules](https://www.kaggle.com/competitions/santa-2026/code)). This checkpoint is **not top 1**.

## Latest public candidates

Each CSV below was replayed locally against `data/raw/puzzles.csv`; all six files covered 1,000 puzzles with zero invalid programs. The public kernel pages are linked for source and run context.

| Kaggle artifact | Run/update time (UTC) | Exact replay | SHA-256 |
|---|---:|---:|---|
| [Ozertuu dataset `best_programs.csv`](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs) and [kernel output](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-330) | dataset 11:12:25.547; kernel 11:12:34.687 | 127,330 | `5E9387A700D9945C64076E6C02E9D3B7ABEF2A202674953D815DDEB911F9E50F` |
| [Goodpjw kernel output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-330) (`submission.csv` and `submission_live_merge.csv`) | 11:13:42.553 | 127,330 | `196BC50B63CB4F3A7639714AC8705D92E9FA1A64B51DE2CE63DC640DE726DA3F` |
| [Ishan Karnick kernel output](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-333) | 11:07:20.827 | 127,333 | `02C09B836ECE4DCAF44F3CA1CC6438B45F0787A249D79CC4726E8F0DC1CDF0BC` |
| [Viktor Barbarich kernel output](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-333) | 11:07:18.430 | 127,333 | `8A163FB28A752D323546D26BA3C7DA03A32F3773F11573E3A07E75A57EE1DF80` |

The Ozertuu dataset and kernel files are byte-identical. Goodpjw's two output files are byte-identical. Ishan's 127,333 output is byte-identical to Alex's 11:03 dataset file. Elias and Viktor's latest outputs do not shorten the 127,330 merge. The ELDLABL0 output shortens scored_0031 by one instruction.

| [Elias Shieh kernel output](https://www.kaggle.com/code/b05204047elias/santa-2026-where-3-000-steps-hide-127-330) | 11:18:59.413 | 127,330 | `E289214C433934A2A7028890DA3D859A546A863D812EB809585F3FC0E62CE2BA` |
| [Viktor Barbarich kernel output, 127,330](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-330) | 11:22:38.727 | 127,330 | `2545B5D3D71D9C04DD50412DDA07569633185920355985AD79B3AE41D91B4A07` |
| [ELDLABL0 structural-analysis output](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis) | 11:22:13.493 | 127,330 | `712090B6F2FDD80C508758A268D915A97DC8F732887AF8926175B063CE940F1F` |

## Merged result

The 11:17 refresh merged with the prior 127,333 frontier at 127,330. Adding the newest Elias, Viktor, and ELDLABL0 outputs gives:

- `data/processed/frontier-plus-1123Z-all.csv`
- **127,329 instructions**, valid on all 1,000 puzzles
- SHA-256 `5167FAFCE4AF9B7B60CD5AE76CE1F75A408304BC6019663829AED413C3DAFBD8`
- Selected rows: 999 from the prior 127,330 frontier and one from ELDLABL0.
- The ELDLABL0 output reduces `scored_0031` from 237 to 236 instructions. The Ozertuu output previously reduced `scored_0230` (202 to 201), `scored_0456` (104 to 103), and `scored_0509` (115 to 114).
- Total savings: five instructions versus the previous 127,334 verified frontier.

Kaggle's top visible score was **124,099** at the 11:23 UTC check, leaving a **3,230-instruction gap** to this local result ([leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard)). No Kaggle submission was made. The leaderboard figure and local replay are separate measurements.

An earlier exploratory candidate, [Pablo Diego Pereira's Deterministic Atlas Solver](https://www.kaggle.com/code/pablodiegoo/santa-2026-deterministic-atlas-solver), replayed at 131,946 on the scored set and 32,650 on practice; merging its output did not improve the 127,333 frontier. Its output and source remain local under ignored `data/raw/`.

## Reproduction and next work

The downloaded files are under ignored `data/raw/kaggle-refresh-2026-11-27T1117Z/`. Replay with `PYTHONPATH=src` and `python -m elfcalc evaluate --puzzles data/raw/puzzles.csv <candidate.csv>`. The merged output was built with `python -m elfcalc build --puzzles data/raw/puzzles.csv --output data/processed/frontier-plus-1117Z.csv data/processed/frontier-127333.csv <candidate.csv>...`.

Next, refresh newly published candidate outputs before running the next full build; prioritize local search that can reduce programs on the hardest shared-target puzzles, and test optimizer changes on practice puzzles before a scored-set holdout. The public candidates improved the 127,334 checkpoint by five instructions. The latest structural-analysis artifact added one instruction of savings; the main remaining work is algorithmic rather than portfolio collection.

## Follow-up check — 2026-11-27 11:47 UTC

- Kaggle CLI public leaderboard check: 124,099 at the top; the local gap remains 3,230 instructions.
- Viktor Barbarich’s 11:38 UTC output replayed validly at 127,329. Its SHA-256 is `48AE9CDBA49644E6398DCA65ED585D6CA26C116ED233FDC3BA11D9C28ABC2062`.
- Rebuilt the portfolio from 105 unique inputs across 137 candidate paths (32 duplicate paths omitted). The total remains **127,329**; the new file contributes no selected rows. Output SHA-256 remains `5167FAFCE4AF9B7B60CD5AE76CE1F75A408304BC6019663829AED413C3DAFBD8`.
- The checked leaderboard score is separate from local replay. No Kaggle submission was made. Machine-readable details are in `evals/frontier-refresh-2026-11-27T1147Z.json`.

## Follow-up check — 2026-11-27 12:11 UTC

- Kaggle CLI public leaderboard check: 124,099 at the top; the local gap is 3,229 instructions.
- Downloaded and replayed the latest ELDLABL0, Goodpjw, Ishan Karnick, and Viktor Barbarich outputs. The new candidates validate at 127,328; Goodpjw and ELDLABL0 are byte-identical. Viktor’s 127,329 animated output duplicates the earlier 11:38 file.
- Rebuilt the portfolio from 108 unique inputs across 143 candidate paths (35 duplicate paths omitted). The total is **127,328**; output SHA-256 `72FDB07A176DDF46D80B52B5D6A518CA87462B32C722D0888950169FD1435A8F`. The ELDLABL0 output shortens `scored_0463` from 96 to 95 instructions.
- No Kaggle submission was made. Machine-readable details are in `evals/frontier-refresh-2026-11-27T1211Z.json`.

## Follow-up check — 2026-11-27 13:19 UTC

- Kaggle CLI showed 124,099 at the top of the public leaderboard. Goodpjw’s 13:14 UTC kernel output replayed at 127,322; the newer Evgen kernel run had no downloadable CSV.
- Merged seven unique new candidate files into the audit. The frontier is **127,322** across 1,000 puzzles, with zero invalid programs. It shortens `scored_0144` from 105 to 104 instructions. The output SHA-256 is `D458A4E3FC322C8CFF95ABD30A7B94E41AC4D606EE3372B18CD238D55AAE2B9D`.
- The manifest now contains 122 unique inputs across 167 candidate paths, with 45 byte-identical duplicates recorded separately. The local gap is 3,223 instructions. No Kaggle submission was made.
- The target-branch-pruning pass saved one instruction on practice but none on the scored set. The CP-SAT practice probe produced no scheduleable proposals; separate records are in `evals/`.
- Machine-readable refresh details are in `evals/frontier-refresh-2026-11-27T1319Z.json`.
