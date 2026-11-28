# Santa 2026 frontier refresh — 2026-11-27

## 14:55 UTC checkpoint

Kaggle CLI showed a best public score of **124,053**, submitted at 14:18:13 UTC. The exact local portfolio is **127,316** across all 1,000 puzzles, leaving a **3,263-instruction gap**. This is not top 1, and no submission was made.

The merged pool contains 139 unique candidate files across 192 candidate paths; 53 byte-identical paths are provenance-only. The 17 new unique files were downloaded from Kaggle kernels and datasets, replayed locally, and merged with the prior 127,322 frontier. The result is valid with zero invalid programs and SHA-256 34E2FC2B4F5510EC1E999BA8BF53F065A4298EE5960853B90B16817E187EC026.

Goodpjw’s 127,316 output supplies the three rows changed since the 14:43 checkpoint: scored_0334 (212 to 211), scored_0588 (132 to 131), and scored_0591 (113 to 112). The later 127,317 and 127,318 candidates did not shorten the merge. A 14:32 Alex Chilton kernel run had no downloadable output file when queried.

Georgy Mamarin’s public tracker reports that, among 232 analyzed puzzles, two-lineage recombination cannot beat the live program on 228; four remain open. This suggests future search should create new intermediate values instead of repeating the same splice. See research/OPTIMIZER-DIRECTIONS.md for the prioritized experiments.

Machine-readable results: evals/frontier-refresh-2026-11-27T1455Z.json. The input manifest is evals/public-audit-inputs.json.

---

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

## Follow-up — 2026-11-27 15:37 UTC

- Downloaded the latest Goodpjw 127,310 and Ishan 127,310 kernel outputs, Goodpjw's alternate live-merge output, and Viktor's 127,311 output. Every CSV replayed validly across all 1,000 scored puzzles; Goodpjw and Ishan's main outputs are byte-identical.
- Rebuilt the pool from 142 unique inputs across 196 candidate paths, omitting 54 byte-identical copies. The frontier is **127,310**, six instructions shorter than the 14:55 checkpoint. It improves `scored_0048` (138→136), `scored_0229` (138→137), `scored_0230` (201→199), and `scored_0606` (151→150). Output SHA-256: `E21517675DC5A287B7C61875071FA37FB5907C44E01EF966CC9C0716CD2A29DA`.
- Kaggle CLI showed 124,053 at the top of the public leaderboard at 15:37 UTC, leaving 3,257 instructions between the local replay and first place. No submission was made.
- The 20-puzzle block-rebuild and three-puzzle shared-synthesis practice pilots found no strict savings at their tested settings. Results and source hashes are in `evals/block-rebuild-practice-pilot-2026-11-27T1520Z.json` and `evals/shared-synthesis-practice-pilot-2026-11-27T1530Z.json`.
- Machine-readable refresh details are in `evals/frontier-refresh-2026-11-27T1530Z.json`.

## Follow-up — 2026-11-27 16:09 UTC

- Goodpjw’s 16:02 output replays at 127,294; the Sargis live-range compactor output replays at 127,295. The newly refreshed pool validates at 127,294, 16 instructions below the previous 127,310 checkpoint.
- The input manifest now pins 148 unique files across 203 candidate paths, with 55 byte-identical copies listed separately. The output SHA-256 is 80723BC1FE97BF3B3E817D221B72CC86A752F59A0CD0DE9916F62DF10710A2CB.
- Kaggle CLI showed 124,053 at the top of the public leaderboard at 16:09 UTC, leaving a 3,241-instruction gap. No submission was made. The detailed replay is in evals/frontier-refresh-2026-11-27T1602Z.json.

## Follow-up — 2026-11-27 16:28 UTC

- Replayed the newest Ozertuu, Goodpjw, Ishan, and ELDLABL0 kernel outputs. All are valid; Ozertuu’s 127,290 file is the best individual candidate.
- Rebuilt the public pool at 127,290, four instructions below the 16:09 checkpoint. The manifest has 153 unique inputs across 208 candidate paths and 55 duplicate paths; output SHA-256: EF6F455AADE01231A5FCE899C4D56CCBC09246733781396F0EC61806A279CF50.
- Kaggle CLI showed 124,053 at the top of the public leaderboard at 16:28 UTC, leaving a 3,237-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1621Z.json.

## Follow-up — 2026-11-27 17:11 UTC

- Replayed the newest Goodpjw, Ozertuu, Ishan, Elias, and ELDLABL0 kernel outputs. All are valid; Goodpjw's 127,267 file is the best individual candidate.
- Rebuilt the public pool at 127,267, 23 instructions below the 16:28 checkpoint. The manifest has 159 unique inputs across 214 candidate paths and 55 duplicate paths; output SHA-256: A0D847A789DC66F34CC570DF0CFA3119D7199AA9A054D443C7B37F3FD0D4F2C3.
- Kaggle CLI showed 124,010 at the top of the public leaderboard at 17:11 UTC, leaving a 3,257-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1710Z.json.

## Follow-up — 2026-11-27 17:30 UTC

- Replayed Goodpjw’s 127,265 Triwalk output and its live-merge artifact. Both are valid and byte-identical; this output is the best new candidate.
- Rebuilt the public pool at 127,265, two instructions below the 17:11 checkpoint. The manifest has 160 unique inputs across 216 candidate paths and 56 duplicate paths; output SHA-256: 7806F37C9EC4563A59FB6312CBC0E7E6BCE872B42DD1220233D81CEB53104D80.
- Kaggle CLI showed 124,010 at the top of the public leaderboard at 17:30 UTC, leaving a 3,255-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1725Z.json.

## Follow-up — 2026-11-27 18:07 UTC

- Replayed the newest Goodpjw, Viktor, and ELDLABL0 kernel outputs. All are valid; Goodpjw’s and Viktor’s 127,263 files are the best new candidates.
- Rebuilt the public pool at 127,263, two instructions below the 17:30 checkpoint. The manifest has 163 unique inputs across 221 candidate paths and 58 duplicate paths; output SHA-256: 231D72BA7E6CE7E8CE6579C6B3E6C8811019664DEB2EBE87858D40F2AFA695AC.
- Kaggle CLI showed 124,010 at the top of the public leaderboard at 18:07 UTC, leaving a 3,253-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1800Z.json.

## Follow-up — 2026-11-27 18:21 UTC

- Replayed the newest Goodpjw, Ishan, ELDLABL0, and Elias kernel outputs. All are valid; the Goodpjw, Ishan, and ELDLABL0 127,240 files tie for the best new candidate.
- Rebuilt the public pool at 127,240, 23 instructions below the 18:07 checkpoint. The manifest has 167 unique inputs across 226 candidate paths and 59 duplicate paths; output SHA-256: 5B3FCDC9A0E799A51F16329FAF466F7EB94D047004AE98EA6C813CA437268463.
- Kaggle CLI showed 124,010 at the top of the public leaderboard at 18:21 UTC, leaving a 3,230-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1820Z.json.


## Follow-up - 2026-11-27 19:18 UTC

- Replayed Goodpjw, Ishan, and Ozertuu 127,209 outputs plus Elias 127,222. All are valid; the Goodpjw and Ozertuu files are byte-identical, and the live-merge output is a distinct valid file.
- Rebuilt the public pool at 127,209, 31 instructions below the 18:21 checkpoint. The manifest has 171 unique inputs across 231 candidate paths and 60 duplicate paths; output SHA-256: 000C751A82FDDB7577A5B0BFC3C0511974C6F2CED315596971E369C28BBCD7E5.
- Kaggle CLI showed 124,010 at the top of the public leaderboard at 19:18 UTC, leaving a 3,199-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1915Z.json.


## Follow-up - 2026-11-27 19:57 UTC

- Replayed Ishan 127,206, Ozertuu 127,204, Goodpjw 127,207, Rishabh 127,213, ELDLABL0 127,208, and Alex 127,207 outputs. All are valid; Goodpjw's two files are byte-identical.
- Rebuilt the public pool at 127,204, 5 instructions below the 19:18 checkpoint. The manifest has 177 unique inputs across 238 candidate paths and 61 duplicate paths; output SHA-256: 089E0048700D50ECC15FB87BD1EDB2F590DD079ED3283D604A65963FACBE07FB.
- Kaggle CLI showed 124,010 at the top of the public leaderboard at 19:57 UTC, leaving a 3,194-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T1948Z.json.


## Follow-up - 2026-11-27 20:11 UTC

- Replayed Ozertuu 127,199, Ishan 127,202, Goodpjw 127,202, and Vignesh 127,202 outputs. All are valid across 1,000 puzzles.
- Rebuilt the public pool at 127,199, 5 instructions below the 19:57 checkpoint. The manifest has 182 unique inputs across 243 candidate paths and 61 duplicate paths; output SHA-256: 5C38E2DB297262E40DAE69C5B2E4B550B69E9EDF9235751E38F1EB054437F680.
- Kaggle CLI showed 123,989 at the top of the public leaderboard at 20:11 UTC, leaving a 3,210-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2008Z.json.


## Follow-up - 2026-11-27 20:36 UTC

- Replayed Ozertuu 127,192, Ishan 127,198, and Goodpjw 127,193 outputs. All are valid across 1,000 puzzles.
- Rebuilt the public pool at 127,192, 7 instructions below the 20:11 checkpoint. The manifest has 186 unique inputs across 247 candidate paths and 61 duplicate paths; output SHA-256: B7E450848FC81CD0E8E56846258BAEE3FD2EB13D5FAC8337DA3F581102AE8DEF.
- Kaggle CLI showed 123,989 at the top of the public leaderboard at 20:36 UTC, leaving a 3,203-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2034Z.json.


## Follow-up - 2026-11-27 21:09 UTC

- Replayed Ozertuu, Ishan, and Goodpjw's 127,189 kernel outputs, ELDLABL0's structural-analysis output, and Lucifer's X-Ray portfolio files. The three 127,189 portfolios are valid; Goodpjw's regular output is byte-identical to Ozertuu's, while its live-merge output is distinct.
- Rebuilt the public pool at 127,189, 3 instructions below the 20:36 checkpoint. The manifest has 195 unique inputs across 258 candidate paths and 63 duplicate paths; output SHA-256: 26E9E0C715DC39DE0F5CC84B2EA5CDACC2F882F241D0F7C80709ED5E9B47491B. Changes are scored_0341 (113 to 112), scored_0533 (105 to 104), and scored_0696 (73 to 72).
- Kaggle CLI showed 123,983 at the top of the public leaderboard at 21:09 UTC, leaving a 3,206-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2109Z.json.


## Follow-up - 2026-11-27 21:52 UTC

- Replayed Ozertuu and Goodpjw's 127,181 outputs, Ishan's 127,184, Avazaku's 127,183, ELDLABL0's 127,186, and Hillside's 127,187 outputs. Every complete CSV was valid across all 1,000 puzzles; Ozertuu's and Goodpjw's regular files are byte-identical, while the live-merge file is distinct.
- Rebuilt the public pool at 127,181, 8 instructions below the 21:09 checkpoint. The manifest has 201 unique inputs across 265 candidate paths and 64 duplicate paths; output SHA-256: 0FF3A1721ABD3FFADEEE9613798022C4956C36BD027B32236811BBBC25B82B7C. Changes are scored_0290 (137 to 135), scored_0543 (90 to 89), scored_0691 (123 to 122), scored_0710 (103 to 102), scored_0743 (95 to 94), scored_0753 (85 to 84), and scored_0775 (112 to 111).
- Kaggle CLI showed 123,978 at the top of the public leaderboard at 21:52 UTC, leaving a 3,203-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2152Z.json.


## Follow-up - 2026-11-27 22:10 UTC

- Replayed Goodpjw's 127,176 outputs, Ishan's 127,178, ELDLABL0's 127,180, and Avazaku's 127,181 outputs. Every complete CSV was valid across all 1,000 puzzles.
- Rebuilt the public pool at 127,176, 5 instructions below the 21:52 checkpoint. The manifest has 206 unique inputs across 270 candidate paths and 64 duplicate paths; output SHA-256: 44B7C29FF80354BE956ACAD9948403E2CC804BAE547177F8AC5636CD4865EC53. Changes are scored_0319 (205 to 204), scored_0704 (108 to 107), scored_0710 (102 to 101), scored_0772 (107 to 106), and scored_0801 (92 to 91).
- Kaggle CLI showed 123,974 at the top of the public leaderboard at 22:10 UTC, leaving a 3,202-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2210Z.json.
## Follow-up - 2026-11-27 22:35 UTC

- Replayed Ozertuu's newest 127,171 kernel output. It is valid across all 1,000 scored puzzles and shortens `scored_0898` from 77 to 76 instructions. Asterios's same-time analysis confirms the row-level change but emitted no submission CSV.
- Rebuilt the public pool at 127,171, one instruction below the 22:23 checkpoint. The manifest has 212 unique inputs across 277 candidate paths and 65 duplicate paths; output SHA-256: `0069DFA99116EA1CEA48881F87954E40D8D57EF00EDC8B39AB46FC1609D5AA29`.
- Kaggle CLI showed 123,964 at the top of the public leaderboard at 22:35 UTC, leaving a 3,207-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2235Z.json.
## Follow-up - 2026-11-27 22:53 UTC

- Replayed six new public outputs from Ozertuu, Goodpjw, Ishan, ELDLABL0, and Hanif. All are valid across the 1,000 scored puzzles; ELDLABL0 supplies three strict improvements and Ozertuu supplies one.
- Rebuilt the public pool at 127,167, four instructions below the 22:35 checkpoint. The manifest has 218 unique inputs across 283 candidate paths and 65 duplicate paths; output SHA-256: `49D544996EFC1A55066FE7B3E5FC1259200DB04103B00AC168A22E8C3111D54A`. Changes are scored_0153 (93 to 91), scored_0297 (112 to 111), and scored_0319 (203 to 202).
- Kaggle CLI showed 123,955 at the top of the public leaderboard at 22:53 UTC, leaving a 3,212-instruction gap. No submission was made. Details are in evals/frontier-refresh-2026-11-27T2245Z.json.

## Follow-up - 2026-11-28 17:13 UTC

- The latest public kernels and dataset refreshes were replayed with the exact local validator. All complete portfolios were valid across all 1,000 scored puzzles.
- The pool moved from 127,167 to 127,159, then to 126,825 from the new kernels, and finally to **126,819** after nine complete dataset files. The six strict row changes are `scored_0114` (159→158), `scored_0593` (220→219), `scored_0813` (210→209), `scored_0844` (243→242), `scored_0907` (105→104), and `scored_0967` (98→97).
- The manifest now pins 256 unique files across 326 candidate paths and 70 duplicate paths. Output SHA-256: `E14CF247594BF156347275BBE96394C128CC05223AC16283B9E32FE3296B9669`.
- Kaggle submission `59064547` scored 126,819. The public leaderboard snapshot was 123,648, leaving a 3,171-instruction gap. Details are in `evals/frontier-refresh-2026-11-28T1713Z.json`.
