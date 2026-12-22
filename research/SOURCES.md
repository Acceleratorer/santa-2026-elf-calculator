# Research sources

Last checked 2026-12-21 17:23 UTC. Kaggle pages and public artifacts change frequently; current retrieval times, exact replay scores, and hashes are in `evals/current-baseline.json` and the latest wave records under `evals/`.

## 2026-12-21 Wave132 refresh and compactor (negative)

- Refreshed [Ishank's frontier programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Goodpjw's DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Viktor's value-graph programs](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-value-graph-lns-programs), [Royalacecat's fusion frontier](https://www.kaggle.com/datasets/royalacecat/santa-2026-fusion-frontier-data), and other recently updated Kaggle datasets and kernels. The complete-portfolio audit checked 24 unique candidates, and the latest-kernel audit checked 16; both found zero strict updates over 124,155.
- The refreshed [Georgy public frontier bank](https://www.kaggle.com/datasets/georgymamarin/santa-2026-two-program-lineages) contained duplicate IDs, so 2,956 rows were audited individually. The exact compactor shortened 21 bank rows, but no result beat the current frontier.
- Implemented an exact DCE/CSE/two-to-one local compactor after reviewing [Santiago Zazo's Apache-2.0 SSA DAG compactor notebook](https://www.kaggle.com/code/santiagozazo/santa-2026-exact-ssa-dag-peephole-compactor). This implementation was tested on the frontier and nine alternate portfolios; it found no strict total reduction. It does not import or execute the notebook code.
- Full replay and Kaggle submission **60228918** both report **124,155**. At 17:23 UTC, `Isaiah @ Tufa Labs` leads at **119,119**; top 1 is not reached. Reuse eligibility is unresolved.
- Evidence: `evals/wave132-summary.json`, `evals/wave132-public-audit.json`, `evals/wave132-latest-kernel-audit.json`, `evals/wave132-georgy-compacted-bank-audit.json`, `evals/wave132-peephole.json`, `evals/replay-20261221-wave132.json`, `evals/submission-60228918.json`, and `evals/leaderboard-refresh-20261221T1723Z.json`.

## 2026-12-21 Wave131 refresh (negative)

- Six unique complete CSVs from refreshed [Goodpjw](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Viktor's value-graph programs](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-value-graph-lns-programs), and recent Dennis, Prvsiyan, and Viktor kernel outputs exact-audited with zero strict updates over 124,155. The rebuilt output hash remained `e8adb89a6b492dfcdc1bd1555d2ec8aec90d8221eff4475a110dd3f8aa23ba4b`.
- The newly updated Ishank dataset listing returned HTTP 404 on download. Submission **60226915** remains COMPLETE. The 15:48 UTC leaderboard still has `wata` at **119,366**.
- Evidence: `evals/wave131-summary.json`, `evals/wave131-public-audit.json`, and `evals/leaderboard-refresh-20261221T1548Z.json`.

## 2026-12-21 Wave130 refresh (current)

- [Alex Chilton's Rudolph programs dataset](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) supplied one strict exact-valid reduction on `scored_0839` (159→158), bringing the portfolio to **124,155**. Alex's refreshed [Rudolph register allocator kernel](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) and refreshed Goodpjw, Omar, Sefa, Viktor, and Leo artifacts were audited; no other strict row update was selected.
- Fourteen SHA-256-unique complete CSVs passed the public portfolio audit with zero invalid rows. A 30-second Triwalk run on the changed row found no further improvement.
- Exact replay passed all 1,000 puzzles, and Kaggle submission **60226915** completed at 124,155. The 15:38 UTC leaderboard has `wata` at **119,366**, leaving a **4,789-instruction** gap.
- Kaggle discussion [766518](https://www.kaggle.com/competitions/santa-2026/discussion/766518) leaves prize eligibility for reused public sequences unresolved; no eligibility claim is made.
- Evidence: `evals/wave130-summary.json`, `evals/wave130-public-audit.json`, `evals/wave130-triwalk.json`, `evals/replay-20261221-wave130.json`, `evals/submission-60226915.json`, and `evals/leaderboard-refresh-20261221T1538Z.json`.

## 2026-12-21 Wave129 refresh (previous)

- [Goodpjw's DAG-LNS programs dataset](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs) supplied one strict exact-valid reduction on `scored_0708` (135→134), bringing the portfolio to **124,156**. [Ozertuu's refreshed open-frontier kernel](https://www.kaggle.com/code/ozertuu/santa-2026-open-frontier-lb-124-156) and other fresh portfolios were exact-audited but supplied no further row update.
- The audit covered 20 SHA-256-unique complete CSVs with zero invalid candidate rows. Ghazaros's refreshed public pool was checked across 23,721 programs without a strict update; two 64-puzzle Triwalk hard-panel runs found none.
- Exact replay passed all 1,000 puzzles, and Kaggle submission **60226030** completed at 124,156. The 15:18 UTC leaderboard has `wata` at **119,366**, leaving a **4,790-instruction** gap.
- Kaggle discussion [766518](https://www.kaggle.com/competitions/santa-2026/discussion/766518) leaves prize eligibility for reused public sequences unresolved; no eligibility claim is made.
- Evidence: `evals/wave129-summary.json`, `evals/wave129-public-audit.json`, `evals/wave129-pool-audit.json`, `evals/wave129-triwalk.json`, `evals/replay-20261221-wave129.json`, `evals/submission-60226030.json`, and `evals/leaderboard-refresh-20261221T1518Z.json`.

## 2026-12-21 Wave127 refresh (previous)

- [Cosmorin's public exact kernel](https://www.kaggle.com/code/cosmorin/santa-2026-world-1-public-exact-124-162) supplied three strict, exact-valid one-instruction reductions. [Ozertuu's open-frontier kernel](https://www.kaggle.com/code/ozertuu/santa-2026-open-frontier-lb-124-161) supplied one more.
- The refreshed [Ozertuu SOTA portfolio dataset](https://www.kaggle.com/datasets/ozertuu/santa-2026-sota-portfolio-programs) supplied the fifth reduction. Kaggle reports Apache-2.0 for the dataset; the downloaded dataset also includes its source credits. The final portfolio replayed at **124,160** and Kaggle submission **60221630** completed at the same score.
- Fourteen candidate CSVs from refreshed public datasets were audited against 124,160 with zero further strict updates. The latest CLI leaderboard snapshot has `wata` at **119,366**, leaving a **4,794-instruction** gap; 4,795 savings are needed to pass.
- Kaggle discussion [766518](https://www.kaggle.com/competitions/santa-2026/discussion/766518) leaves prize eligibility for reused public sequences unresolved. Record attribution and do not claim eligibility.
- Evidence and hashes: `evals/wave127-summary.json`, `evals/wave127-public-data-audit.json`, `evals/replay-20261221-wave127.json`, `evals/submission-60221630.json`, and `evals/leaderboard-refresh-20261221T1343Z.json`.

## 2026-12-20 Wave112 refresh (previous)

- The Ishank Frontier Programs dataset updated at 14:35 UTC; its new submission CSV has the same SHA-256 as Wave111. Alex Chilton's [Rudolph register allocator kernel](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) completed at 14:51 UTC and published a full submission.
- Wave112 exact-audited two unique candidates; both were valid and neither shortened the 124,175 frontier. The Alex run log reports 1,479,926 instructions for its own solver and 124,175 after public merge and polishing.
- The exact-valid 124,175 frontier was resubmitted as Kaggle **60171795** and completed at **124,175**. Its CSV is SHA-identical to the replayed Wave112 output. The 15:07 UTC CLI leaderboard still has wata at **119,366**, a **4,809-instruction** gap.
- Evidence: evals/live-refresh-20261220-wave112.json, evals/replay-20261220-wave112.json, evals/submission-60171795.json, and evals/leaderboard-refresh-20261220T1507Z.json.

## 2026-12-20 Wave111 refresh (previous)

- Refreshed [Ishank Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Lucifer X-Ray Programs](https://www.kaggle.com/datasets/lucifer19/elf-calculator-x-ray-programs), [Goodpjw DAG-LNS Programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Ozertuu SOTA Portfolio Programs](https://www.kaggle.com/datasets/ozertuu/santa-2026-sota-portfolio-programs), [Sefa HyperWalk Programs](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988), and [Leo Ice and Fire Programs](https://www.kaggle.com/datasets/leoprovorov/santa-2026-ice-and-fire-programs), plus Leo's [Cut & Regrow kernel](https://www.kaggle.com/code/leoprovorov/cut-regrow-value-set-search-santa-2026). The full-portfolio audit covered 22 SHA-256-unique CSVs with zero invalid rows and zero strict updates at **124,175**.
- Lucifer's 34 partial patch files were row-audited separately: 2,826 candidate rows, zero rows shorter than the current frontier. The merged output stayed byte-identical at SHA-256 5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f.
- The [Katsudonchan 124,168 verifier notebook](https://www.kaggle.com/code/katsudonchan/124-168-santa-verified-public-lab) has no published merged submission CSV. Its available log checks two 124,175 inputs, so the 124,168 claim cannot be replayed from the public output artifact.
- Submission **60170515** is COMPLETE at **124,175**. The fresh CLI leader is wata at **119,366**, leaving a **4,809-instruction** gap; top 1 is not reached.
- Evidence: evals/live-refresh-20261220-wave111.json, evals/lucifer-partial-audit-20261220-wave111.json, evals/replay-20261220-wave111.json, evals/submission-60170515.json, and evals/leaderboard-refresh-20261220T1434Z.json.

## 2026-12-20 Wave108–110 refresh (previous)

- Wave108 audited 45 unique candidates from 38 kernels. Avazaku's register-pressure output shortened scored_0154 (143→141) and scored_0826 (186→185), lowering the frontier from **124,178** to **124,175**.
- Waves109 and 110 found no further strict updates. Wave109's four complete CSVs and 23,721-program Ghazaros pool audit had no improvements; Wave110's three candidate CSVs also had none.
- Submissions **60167076**, **60169620**, and **60169949** all completed at **124,175**.
- Evidence: evals/live-refresh-20261220-wave108.json, evals/live-refresh-20261220-wave109.json, evals/ghazaros-pool-audit-20261220-wave109.json, and evals/live-refresh-20261220-wave110.json.

## 2026-12-20 Wave107 refresh (previous)

- Eight refreshed Kaggle datasets (Ishank, Ozertuu, Borui, Sefa, Georgy, Goodpjw, Ghazaros, and Leo) yielded 14 SHA-256-unique complete candidate CSVs. The audit found no invalid rows and no strict updates over **124,178**. Leo's four variant files were byte-identical to the Wave106 versions; all 100 reconstructed variants had already replayed valid and supplied no strict update.
- Leo's latest Triwalk/value-set LNS kernel published a complete `submission.csv`, which replayed at 124,178. The public Katsudonchan kernel title says 124,171, but its available log validates 124,180 and 124,178 inputs and publishes no 124,171 CSV, so that claim remains unverified.
- Kaggle's Models listing surfaced [Sefa's complexity predictor](https://www.kaggle.com/models/sefacicek46/santa-2026-elf-calculator-complexity-predictor) and [SansTVQX's difficulty model](https://www.kaggle.com/models/sanstvqx/elf-difficulty-model). Metadata was inspected; the CLI file-list call with a guessed sklearn variation failed with `MODEL_FRAMEWORK_SKLEARN`, so neither model artifact was loaded or used.
- Kaggle's [official evaluation page](https://www.kaggle.com/competitions/santa-2026/overview/evaluation) confirms total instructions are minimized and there is no public/private leaderboard split. In [Ehan Mallick's compute-versus-algorithm discussion](https://www.kaggle.com/competitions/santa-2026/discussion/763764), a Hillside Collective comment suggests structurally different seeds and register-pressure repair; treat that as a hypothesis, not a result.
- Exact replay and submission **60160738** both returned **124,178**. The fresh CLI leader is `wata` at **119,366**, leaving a **4,812-instruction** gap. Top 1 is not reached.
- Evidence: [`evals/live-refresh-20261220-wave107.json`](../evals/live-refresh-20261220-wave107.json), [`evals/replay-20261220-wave107.json`](../evals/replay-20261220-wave107.json), [`evals/submission-60160738.json`](../evals/submission-60160738.json), and [`evals/leaderboard-refresh-20261220T1217Z.json`](../evals/leaderboard-refresh-20261220T1217Z.json).

## 2026-12-20 Wave105 refresh (previous)

- The refreshed [Ishank frontier dataset](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs) and a new [GPU Pollard-Rho kernel](https://www.kaggle.com/code/superduperspacezebra/santa-2026-gpu-pollard-rho-surgeon-3-map-gap-a) were downloaded and audited. Their two unique CSV outputs supplied no strict row update over **124,178**.
- Exact replay and Kaggle submission **60159598** both returned **124,178**. The live CLI leader is `wata` at **119,366**, leaving a **4,812** gap; top 1 is not reached.
- Evidence: [`evals/live-refresh-20261220-wave105.json`](../evals/live-refresh-20261220-wave105.json), [`evals/replay-20261220-wave105.json`](../evals/replay-20261220-wave105.json), [`evals/submission-60159598.json`](../evals/submission-60159598.json), and [`evals/leaderboard-refresh-20261220T0930Z.json`](../evals/leaderboard-refresh-20261220T0930Z.json).

## 2026-12-19 wave88 frontier (previous)

- [Dennis — Public Program Portfolio](https://www.kaggle.com/code/dennis6886/santa-2026-public-program-portfolio) supplied the strict `scored_0694` reduction (140→139); the merged portfolio is exact-valid at **124,203**.
- The full audit covered 23 unique CSV artifacts. The refreshed HyperWalk output added no shorter row; the duplicate-ID Georgy bank was separately scanned and added no valid improvement.
- Kaggle submission **60117862** is COMPLETE at **124,203**. The CLI leaderboard has `wata` at **119,490**, leaving a verified gap of **4,713**. Top 1 is not reached.
- Evidence: [`evals/live-refresh-20261219-wave88-all.json`](../evals/live-refresh-20261219-wave88-all.json), [`evals/georgy-bank-row-audit-20261219-wave88.json`](../evals/georgy-bank-row-audit-20261219-wave88.json), [`evals/submission-60117862.json`](../evals/submission-60117862.json), and [`evals/leaderboard-refresh-20261219T1444Z.json`](../evals/leaderboard-refresh-20261219T1444Z.json).

## 2026-12-19 wave87 frontier (previous)

- [Ozertuu — Open Frontier LB 124,204](https://www.kaggle.com/code/ozertuu/santa-2026-open-frontier-lb-124-204) supplied the strict `scored_0350` reduction (50→48); the merged portfolio is exact-valid at **124,204**.
- The refreshed [Borui live-intel frontier](https://www.kaggle.com/code/boruikang/santa-2026-live-intel-frontier-lb-124-206) and [Sameer intermediate-disappearance search](https://www.kaggle.com/code/sameershaikh27/santa-2026-can-one-intermediate-disappear) added no shorter rows.
- Kaggle submission **60115948** is COMPLETE at 124,204. The CLI leaderboard still has `wata` at **119,490**, leaving a verified gap of **4,714**. Top 1 is not reached.
- Evidence: [`evals/live-refresh-20261219-wave87.json`](../evals/live-refresh-20261219-wave87.json), [`evals/submission-60115948.json`](../evals/submission-60115948.json), and [`evals/leaderboard-refresh-20261219T1346Z.json`](../evals/leaderboard-refresh-20261219T1346Z.json).

## 2026-12-19 wave84–85 live refresh

- The [Cosmorin public-exact kernel](https://www.kaggle.com/code/cosmorin/santa-2026-world-1-public-exact-124-206) supplied the only strict row reduction: `scored_0040` 161→160, bringing the exact-valid frontier to **124,206**.
- Six later complete portfolios from [Viktor](https://www.kaggle.com/code/viktorbarbarich/100k-is-probably-out-of-reach-trying-to-prove-it), [Borui](https://www.kaggle.com/code/boruikang/santa-2026-live-intel-frontier-lb-124-206), [Ghazaros](https://www.kaggle.com/code/ghazarosbarseghyan91/santa-2026-error-chunk-merge), [Leo](https://www.kaggle.com/code/leoprovorov/engine-race-triwalk-vs-value-set-lns), [Dennis](https://www.kaggle.com/code/dennis6886/santa-2026-public-program-portfolio), and [Naminorin](https://www.kaggle.com/code/fhjzwh/santa-2026-world-1-public-exact-124-206) were exact-audited with no strict row updates.
- The Georgy lineage-bank audit checked 2,795 rows across 985 puzzle IDs and found no shorter row. The 23,721-program Ghazaros JSON pool had no program shorter than the current selected row for its puzzle in a length-only prefilter.
- The latest leaderboard snapshot keeps `wata` at **119,490**, leaving a **4,716-instruction** gap. Submission **60114040** is COMPLETE at 124,206.
- Evidence and hashes: [`evals/live-refresh-20261219-wave84-full.json`](../evals/live-refresh-20261219-wave84-full.json), [`evals/live-refresh-20261219-wave85-kernels.json`](../evals/live-refresh-20261219-wave85-kernels.json), [`evals/georgy-bank-row-audit-20261219-wave85.json`](../evals/georgy-bank-row-audit-20261219-wave85.json), [`evals/ghazaros-pool-length-audit-20261219-wave84.json`](../evals/ghazaros-pool-length-audit-20261219-wave84.json), and [`evals/submission-60114040.json`](../evals/submission-60114040.json).

## 2026-12-19 wave81 public refresh

- The refreshed [Jinusun register-wall atlas](https://www.kaggle.com/code/jinusun/santa-2026-lb-124-208-register-wall-atlas), [OpPrime six-program portfolio](https://www.kaggle.com/code/farshidamira/opprime-six-public-programs-in-1-place), and [Borui live-intel frontier](https://www.kaggle.com/code/boruikang/santa-2026-live-intel-frontier-lb-124-208) outputs supplied no shorter valid row.
- The [Ishan frontier dataset](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs) was refreshed and its program file duplicated an already audited artifact. The two initial passes found no strict updates; the expanded three-pass audit covered six unique candidate files.
- The completed [Ghazaros verified-merge kernel](https://www.kaggle.com/code/ghazarosbarseghyan91/santa-2026-verified-merge) and [Viktor search kernel](https://www.kaggle.com/code/viktorbarbarich/100k-is-probably-out-of-reach-trying-to-prove-it) each produced a valid 124,208 portfolio. Neither added a strict row; the expanded three-pass audit covered six unique CSVs.
- The [community report on O(1) DAG search](https://www.kaggle.com/competitions/santa-2026/discussion/769588) supports testing new construction lineages rather than repeating local polishing; prioritize structurally different seeds.
- Evidence: [`evals/live-refresh-20261219-wave81-summary.json`](../evals/live-refresh-20261219-wave81-summary.json), [`evals/live-refresh-20261219-wave81.json`](../evals/live-refresh-20261219-wave81.json), [`evals/live-refresh-20261219-wave81-final.json`](../evals/live-refresh-20261219-wave81-final.json), and [`evals/submission-60109844.json`](../evals/submission-60109844.json).

## 2026-12-19 wave80 public refresh

- The [Goodpjw gap-guided GPU rebuild](https://www.kaggle.com/code/goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-124-208) supplied `scored_0206` at 139 instructions, lowering the exact-valid frontier to **124,208**.
- Two audit passes covered 12 unique complete CSV candidates, including refreshed [Sefa HyperWalk](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988) and [Ozertuu SOTA portfolio](https://www.kaggle.com/datasets/ozertuu/santa-2026-sota-portfolio-programs) datasets plus recent Sefa, Ozertuu, and [Dennis portfolio](https://www.kaggle.com/code/dennis6886/santa-2026-public-program-portfolio) kernel outputs. The follow-up found no further strict row.
- Evidence: [`evals/live-refresh-20261219-wave80-summary.json`](../evals/live-refresh-20261219-wave80-summary.json), [`evals/live-refresh-20261219-wave80.json`](../evals/live-refresh-20261219-wave80.json), and [`evals/live-refresh-20261219-wave80-final.json`](../evals/live-refresh-20261219-wave80-final.json).

## 2026-12-19 wave79 public refresh

- The refreshed [Goodpjw DAG-LNS dataset](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs) and [gap-guided GPU rebuild kernel](https://www.kaggle.com/code/goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-124-209) supplied `scored_0157` at 139 instructions, lowering the exact-valid frontier to **124,209**.
- The refreshed [Sefa HyperWalk dataset](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988) and completed [Pollard-Rho kernel](https://www.kaggle.com/code/sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-209) were also audited; the kernel output was byte-identical to its dataset artifact and added no further row.
- Evidence: [`evals/live-refresh-20261219-wave79-summary.json`](../evals/live-refresh-20261219-wave79-summary.json), [`evals/live-refresh-20261219-wave79.json`](../evals/live-refresh-20261219-wave79.json), and [`evals/live-refresh-20261219-wave79-final.json`](../evals/live-refresh-20261219-wave79-final.json).

## 2026-12-19 wave78 public refresh

- The refreshed [Sefa HyperWalk program dataset](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988) supplied `scored_0206` at 140 instructions and `scored_0332` at 126, lowering the exact-valid frontier to **124,210**.
- Sefa's public beam-dictionary kernel errored on an outdated 124,481 assertion after computing 124,210; the published dataset artifact was downloaded separately and exact-replayed. Evidence is in [`evals/live-refresh-20261219-wave78.json`](../evals/live-refresh-20261219-wave78.json).
- A complexity-model-guided, 300-second native search over the 15 highest adjusted residuals found no additional improvement; see [`evals/model-guided-wave78-negative.json`](../evals/model-guided-wave78-negative.json).

## 2026-12-19 wave77 public refresh

- The refreshed [Ghazaros KG-state dataset](https://www.kaggle.com/datasets/ghazarosbarseghyan91/santa-2026-kg-state) supplied `scored_0733` at 85 instructions, one below the prior 86-instruction row.
- The 17-file audit and selected frontier are recorded in [`evals/live-refresh-20261219-wave77.json`](../evals/live-refresh-20261219-wave77.json); the submission and exact replay are in [`evals/submission-60102725.json`](../evals/submission-60102725.json) and [`evals/replay-20261219-wave77.json`](../evals/replay-20261219-wave77.json).

## 2026-12-11 wave19 public refresh

- The refreshed [Alex Chilton Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) supplied `scored_0540` at 154 instructions, lowering the exact-valid frontier to 124,782.
- The surrounding changed kernel and dataset wave was exact-audited before selection; full hashes, replay, submission, and leaderboard evidence are pinned in [`evals/live-refresh-20261211-wave19.json`](../evals/live-refresh-20261211-wave19.json).

## 2026-12-11 wave16 public refresh

- The refreshed [Goodpjw DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs) supplied `scored_0344` at 149 instructions, lowering the exact-valid frontier to 124,783.
- The native optimizer negative control and the full wave provenance are pinned in [`evals/live-refresh-20261211-wave16.json`](../evals/live-refresh-20261211-wave16.json) and [`evals/native-elfopt-20261211T2017Z.json`](../evals/native-elfopt-20261211T2017Z.json).

## 2026-12-11 wave15 public refresh

- The refreshed [Alex Chilton Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) supplied the two strict rows selected for the 124,784 frontier.
- The surrounding changed kernel and dataset wave was exact-audited before selection; full hashes, replay, submission, and leaderboard evidence are pinned in [`evals/live-refresh-20261211-wave15.json`](../evals/live-refresh-20261211-wave15.json).

## 2026-12-11 16:49 UTC leaderboard refresh

- The latest [Kaggle CLI leaderboard snapshot](../evals/leaderboard-refresh-20261211T1649Z.json) shows `Grinch's Ultimatum` at **122,120**, `Victor Mercklé` at **122,125**, and `wata` at **122,215** against the verified local frontier of **124,787**.

## 2026-12-11 wave14 public refresh

- [Alex Chilton — Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) supplied 22 strict rows; the retried [Rudolph allocator kernel](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) supplied two additional strict rows.
- The surrounding wave included refreshed [Goodpjw DAG-LNS](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Ishan Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Sefa Hyperwalk](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988), and other public artifacts; candidate bytes were exact-audited before selection.
- The exact-valid merge, retry provenance, and leaderboard snapshot are pinned in [`evals/live-refresh-20261211-wave14.json`](../evals/live-refresh-20261211-wave14.json). Raw downloads remain outside Git under `work/`.

## 2026-12-10 wave13 public refresh

- [Alex Chilton — Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) was refreshed through 13:30 UTC and supplied all 68 selected strict rows in the 124,819 frontier.
- The surrounding public wave included [Goodpjw — DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Ishan Karnick — Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Kindasomethin — Exact Portfolio Checkpoints](https://www.kaggle.com/datasets/kindasomethin/santa-2026-exact-portfolio-checkpoints), [Ozertuu — Verified Programs](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs), and updated public kernels from the frontier authors; all candidate bytes were audited locally before selection.
- The exact-valid merge and leaderboard snapshot are pinned in [`evals/live-refresh-20261210-wave13.json`](../evals/live-refresh-20261210-wave13.json). Raw downloads remain outside Git under `work/`.

## 2026-12-07 09:10 UTC leaderboard refresh

- The live Kaggle CLI snapshot reports `Smart Santa 🎅` at **122,577**, `wata` at **122,578**, and `ghostmaxxx` at **122,586**.
- The exact-valid local frontier remains **125,095**, leaving a verified gap of **2,518 instructions**. Top 1 remains unreached.
- Evidence: [`evals/leaderboard-refresh-20261207T0910Z.json`](../evals/leaderboard-refresh-20261207T0910Z.json) and [`evals/current-baseline.json`](../evals/current-baseline.json).

## 2026-12-06 22:50 UTC late-wave sources

- [Sefa Çiçek — Beam-Dict Open Frontier LB 125,095](https://www.kaggle.com/code/sefacicek46/santa-2026-beam-dict-open-frontier-lb-125-095) supplied the strict `scored_0154` 147→146 row used in submission `59461725`.
- [Ozertuu — SOTA Portfolio LB 125,095](https://www.kaggle.com/code/ozertuu/santa-2026-sota-portfolio-lb-125-095), [Sefa Çiçek — Hyperwalk LB 125,095](https://www.kaggle.com/code/sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-125-095), and [Goodpjw — Triwalk LB 125,095](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-125-095) were replayed; no additional strict row beat 125,095.
- [John Taylor AI — GPU-IO dataset](https://www.kaggle.com/datasets/johntaylorai/santa-2026-gpu-io) was refreshed with its C++ sources. All 13 engines compiled locally; bounded CPU/C++ runs produced no strict update. Keep the raw source under ignored `work/` and cite the row-wise audit in `evals/`.
- The live CLI snapshot at 22:50 UTC reports Smart Santa 122,585, ghostmaxxx 122,586, and wata 122,612. The top-1 result remains unverified and unreached.

## 2026-12-06 22:06 UTC frontier refresh

- [Avazaku — Live-Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor) supplied two strict exact-valid rows (`scored_0154`, 148→147, and `scored_0531`, 174→173), lowering the merged frontier from 125,098 to **125,096**.
- The same wave audited fresh outputs from [Jinusun](https://www.kaggle.com/code/jinusun/santa-2026-lb-125-096-register-wall-atlas), [ELDLABL0](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis), [Sefa Cicek](https://www.kaggle.com/code/sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-125-096), [Ozertuu](https://www.kaggle.com/code/ozertuu/santa-2026-sota-portfolio-lb-125-096), [Goodpjw](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-125-096), [Kindasomethin](https://www.kaggle.com/code/kindasomethin/santa-2026-exact-portfolio-frontier-125097), and [Mahdi Seddigh](https://www.kaggle.com/code/mahdiseddigh/santa-2026-public-submission-merger); no additional strict rows were selected.
- Exact replay and Kaggle submission `59460550` agree at 125,096. Evidence: `evals/live-refresh-20261207-new-kernels.json`, `evals/leaderboard-refresh-20261206T2206Z.json`, and `evals/current-baseline.json`.

## 2026-12-06 22:09 UTC negative control

- [Viktor Barbarich — animated search output](https://www.kaggle.com/code/viktorbarbarich/search-animated-in-3blue1brown-style-125-096) and [Viktor's two-free-points output](https://www.kaggle.com/code/viktorbarbarich/two-free-points-fit-it-into-48-registers) were downloaded; their unique submission bytes tied the 125,096 frontier.
- [Borui — live leaderboard and baseline intel](https://www.kaggle.com/code/boruikang/santa-2026-live-leaderboard-and-baseline-intel) produced no submission CSV. No strict update was found. Evidence: `evals/live-refresh-20261207-new-kernels2.json`.

## 2026-12-06 22:24 UTC dataset negative control

- Fresh versions of [Ishan Karnick's frontier programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Viktor Barbarich's best programs](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-best-programs-explained), [Viktor's value-graph programs](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-value-graph-lns-programs), and [Prvsiyan's programs](https://www.kaggle.com/datasets/prvsiyan/santa-is-not-happy-programs) were downloaded and exact-audited.
- The updated Prvsiyan compressed JSON map was independently converted to a 1,000-row CSV and replayed; no candidate row beat 125,096. Evidence: `evals/live-refresh-20261207-new-datasets.json` and `evals/live-refresh-20261207-prvsiyan-json.json`.

## 2026-12-06 20:57 UTC frontier refresh

- [Kindasomethin — Exact Portfolio Checkpoints](https://www.kaggle.com/datasets/kindasomethin/santa-2026-exact-portfolio-checkpoints) supplied 11 strict exact-valid rows, lowering the merged frontier from 125,113 to **125,099**.
- [Mahdi Seddigh — Submission Harvest](https://www.kaggle.com/datasets/mahdiseddigh/santa-2026-submission-harvest) and [Lucifer19 — X-Ray Programs](https://www.kaggle.com/datasets/lucifer19/elf-calculator-x-ray-programs) were included in the same 300-portfolio audit and supplied no additional strict rows.
- Seven latest kernel artifacts from five represented sources — [Alex Chilton](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator), [Hillside Collective](https://www.kaggle.com/code/hillsidecollective/hillside-open-frontier-verified), [Jinusun](https://www.kaggle.com/code/jinusun/santa-2026-lb-125-098-register-wall-atlas), [Goodpjw](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-125-098), and [Kindasomethin](https://www.kaggle.com/code/kindasomethin/santa-2026-exact-portfolio-frontier-125099) — were exact-audited; Alex supplied `scored_0424` at 193 instructions, lowering the frontier to **125,098**.
- Exact replay and Kaggle submission `59458570` agree at 125,098. Evidence: `evals/live-refresh-20261206-wave4.json`, `evals/live-refresh-20261206-wave5.json`, `evals/leaderboard-refresh-20261206T2057Z.json`, and `evals/current-baseline.json`.

## 2026-12-06 14:12 UTC frontier refresh

- [Alex Chilton — Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) supplied `scored_0154` at 148 instructions, improving the merged exact-valid frontier from 125,114 to **125,113**.
- The refresh also audited current outputs from [Goodpjw](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Ishan Karnick](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Viktor Barbarich](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-value-graph-lns-programs), [Ozertuu](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs), [ZhuRunda](https://www.kaggle.com/datasets/zhurunda/santa-2026-verified-frontier-programs), [Mahdi](https://www.kaggle.com/datasets/mahdiseddigh/santa-2026-submission-harvest), and other public sources. The full audit covered 314 SHA-256-unique complete portfolios.
- Exact replay and Kaggle submission `59444460` agree at 125,113. Evidence: `evals/live-refresh-20261206-wave3.json`, `evals/leaderboard-refresh-20261206T1412Z.json`, and `evals/current-baseline.json`.

## 2026-12-03 15:51 UTC frontier refresh

- [Ishan Karnick — Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs) was refreshed at 15:27 UTC and replayed locally. Its submission supplied `scored_0953` at 169 instructions, improving the merged frontier from 125,230 to **125,229**.
- [Evgen Dvorkin — Arithmetic Program Atlas](https://www.kaggle.com/datasets/evgendvorkin/santa-2026-arithmetic-program-atlas), [Sefa Cicek — HYPERWALK programs](https://www.kaggle.com/datasets/sefacicek46/santa-2026-hyperwalk-programs-127988), and [Alex Chilton — Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) were also audited; they supplied no strict rows.
- Exact replay and Kaggle submission `59308881` agree at 125,229. Evidence: `evals/live-refresh-20261203.json`, `evals/leaderboard-refresh-20261203T1551Z.json`, and `evals/current-baseline.json`.

## Competition pages and data

- [Santa 2026 competition overview](https://www.kaggle.com/competitions/santa-2026)
- [Official competition data](https://www.kaggle.com/competitions/santa-2026/data)
- [Official competition code](https://www.kaggle.com/competitions/santa-2026/code)
- [Official competition models](https://www.kaggle.com/competitions/santa-2026/models)
- [Official competition discussion](https://www.kaggle.com/competitions/santa-2026/discussion)
- [Kaggle API documentation](https://www.kaggle.com/docs/api)

## Latest public candidates checked

The latest exact public-input merge replays to 125,303 instructions across all 1,000 scored puzzles. The best visible leaderboard score was 123,500 at 02:54 UTC, leaving 1,803 instructions between the local portfolio and first place. Kaggle submission `59134871` returned 125,303. The input hashes are in evals/public-audit-inputs.json; the exact replay is recorded in evals/current-baseline.json and evals/frontier-refresh-2026-11-30T0203Z.json.

- Earlier snapshot: [Ozertuu — Multi-Engine Frontier, 127,644](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-644). The Kaggle CLI reported an unknown license when this version was retrieved; its portfolio remains local and is not redistributed here.
- [Ozertuu — Verified Programs dataset](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs).
- [Asterios Panoras — Elf Programs and Experiments](https://www.kaggle.com/datasets/asteriospanoras/santa-2026-elf-programs-and-experiments), Apache-2.0.
- [Alex Chilton — Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs), CC0-1.0.
- [Ishan Karnick — Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), Apache-2.0.
- [Viktor Barbarich — Value-Graph LNS programs](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-value-graph-lns-programs), CC0-1.0.
- [Farshid Amira — OpPrime Dataset](https://www.kaggle.com/datasets/farshidamira/opprime-dataset). Its latest checked output duplicated an already audited candidate file.
- [Ozertuu - Multi-Engine Frontier, 127,330](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-330). Kernel output run at 11:12:34 UTC; exact replay 127,330.
- [Viktor Barbarich — Value-Graph LNS, 127,334](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-334), run at 10:45 UTC; exact replay 127,334.
- [Ishan Karnick — Frontier Programs, 127,340](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-340), run at 10:33 UTC.
- [Goodpjw - Triwalk Live Annealing, 127,340](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-340), run at 10:18 UTC and replayed locally. Later 127,333 and 127,330 outputs were retrieved and replayed; the 127,330 portfolio is in the current merged frontier.
- [Viktor Barbarich — Value-Graph LNS, 127,340](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-340), run at 10:29 UTC.
- [Elias Shieh — Where 3,000 Steps Hide, 127,345](https://www.kaggle.com/code/b05204047elias/santa-2026-where-3-000-steps-hide-127-345), run at 09:47 UTC.
- [ByteTraveller — Verified Frontier, 127,356](https://www.kaggle.com/code/bytetraveller/santa-2026-127356-verified-frontier), run at 08:59 UTC.
- [RoyalAceCat — Public Frontier, 127,359](https://www.kaggle.com/code/royalacecat/santa-2026-public-frontier-score-127-359), run at 08:49 UTC.
- [Evgen Dvorkin — Inside the Elf’s Calculator, 127,361](https://www.kaggle.com/code/evgendvorkin/santa-2026-inside-the-elf-s-calculator), run at 08:52 UTC.
- [AADIGUPTA — Verified Programs, 127,357](https://www.kaggle.com/code/aadigupta7686/santa-2026-verified-programs-127-357), run at 08:47 UTC.
- [Goodpjw - Triwalk Live Annealing, 127,330](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-330). Kernel output run at 11:13:42 UTC; exact replay 127,330.
- [Ishan Karnick - Frontier Programs, 127,333](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-333). Kernel output run at 11:07:20 UTC; exact replay 127,333.
- [Viktor Barbarich - Value-Graph LNS, 127,333](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-333). Kernel output run at 11:07:18 UTC; exact replay 127,333.
- [Elias Shieh - Where 3,000 Steps Hide, 127,330](https://www.kaggle.com/code/b05204047elias/santa-2026-where-3-000-steps-hide-127-330). Kernel output run at 11:18:59 UTC; exact replay 127,330.
- [Viktor Barbarich - Value-Graph LNS, 127,330](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-330). Kernel output run at 11:22:38 UTC; exact replay 127,330.
- [ELDLABL0 - Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis). Kernel output run at 11:22:13 UTC; exact replay 127,330 and one instruction saved when merged.
- [Viktor Barbarich - Value-Graph LNS, 127,329](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-329). Output downloaded at 11:38 UTC and replayed locally at 127,329; it adds no selected rows to the merged portfolio.
- [ELDLABL0 - Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis). Kernel output run at 12:02:45 UTC, replayed at 127,328; it shortens scored_0463 by one instruction when merged.
- [Goodpjw - Triwalk Live Annealing, 127,328](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-328). Kernel output run at 11:40:53 UTC; byte-identical to the ELDLABL0 output.
- [Ishan Karnick - Frontier Programs, 127,328](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-328). Kernel output run at 11:41:39 UTC.
- [Viktor Barbarich - Value-Graph LNS, 127,328](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-328). Kernel output run at 11:55:15 UTC; locally replayed at 127,328.
- [Goodpjw - Triwalk Live Annealing, 127,322](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-322). Kernel output run at 13:14:50 UTC; exact replay 127,322 and one instruction saved when merged.
- [Vignesh - Free-Order CP-SAT DAG Optimizer](https://www.kaggle.com/code/vigneshsankar1962/santa-2026-free-order-cp-sat-dag-optimizer). Its local five-puzzle practice probe returned no scheduleable candidate; details are in evals/cpsat-practice-pilot-2026-11-27T1327Z.json.
- [OpPrime - Six Public Programs](https://www.kaggle.com/code/farshidamira/opprime-six-public-programs-in-1-place). Output replayed at 127,323; it did not shorten the merged frontier.
- [Pablo Diego Pereira - Deterministic Atlas Solver](https://www.kaggle.com/code/pablodiegoo/santa-2026-deterministic-atlas-solver). Exact replay 131,946 scored and 32,650 practice; merging it did not improve the 127,333 frontier.

The manifest pins 218 unique files from 283 candidate paths; it lists 65 duplicate paths separately and records per-file source links and available retrieval/run versions. The official sample submission and one seed portfolio are excluded from the candidate pool. Raw Kaggle files and the generated portfolio stay outside Git.

## Optimizer ideas tested locally

- [Ross Wade — Santa 2026 Elf Calculator, Proved](https://www.kaggle.com/datasets/rosswade/santa-2026-elf-calculator-proved), CC0-1.0. Its value-walk code was used for a bounded pilot.
- [goodpjw2008 — Santa 2026 DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), Apache-2.0. Its triwalk optimizer was used for a bounded pilot.
- [Atakan — Joint Recipes for Large Puzzles](https://www.kaggle.com/code/atakanaldemir/santa-2026-joint-recipes-for-large-puzzles) motivated a joint recipe search.
- Asterios’s jointcut and suffix tools were tested from the Apache-2.0 dataset above.
- Exact pilot scopes and results are stored in evals/value-walk-pilot.json, evals/rudolph-pilot.json, evals/jointcut-pilot.json, and evals/suffix-rebuild-pilot.json.

Notebook copies from earlier research remain local under research/notebooks and are excluded from Git. Their source pages and use notes are in research/notebooks/README.md. Follow each page’s license before redistributing notebook content.

An earlier Kaggle CLI search for Santa 2026 models returned none. The competition discussion URL was checked, but the available page retrieval returned no readable post text, so this source list does not rely on discussion claims. Historical experiment details belong in logs/experiment-log.md.

## 2026-11-27 14:55 UTC refresh

- [Georgy Mamarin — Public Frontier Tracker](https://www.kaggle.com/datasets/georgymamarin/santa-2026-two-program-lineages). Its 127,321 tracker snapshot includes puzzle headroom, source lineage, frontier history, and an exact two-lineage recombination study.
- [Goodpjw — Santa 2026 DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), Apache-2.0. The 14:49 UTC dataset refresh includes the 127,316 program file and separate C++ search stages such as window, target-block, shared-synthesis, and interface searches. These are future practice-first experiments; they have not all been run in this repository.
- [Alex Chilton — Rudolph the Red-Nosed Register Allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator). Its retrieved 127,320 candidate was replayed; the 14:32 run had no downloadable CSV when requested through the Kaggle CLI.
- [ELDLABL0 — Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis) and [Avazaku — Live-Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor) were replayed at 127,317 and 127,322 respectively.
- [Goodpjw — Triwalk Live Annealing, 127,319](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-319), [Ishan Karnick — Frontier Programs, 127,319](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-319), and [Viktor Barbarich — Value-Graph LNS, 127,319](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-319) were replayed. Byte-identical outputs are recorded as duplicate paths in the manifest.
- [Goodpjw — Triwalk Live Annealing, 127,316](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-316) and the refreshed Goodpjw dataset contain byte-identical 127,316 candidates. This candidate supplies the latest three one-instruction improvements.
- The later [Viktor 127,317](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-317), [Ishan 127,318](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-318), and [ELDLABL0 structural-analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis) outputs were replayed but did not beat 127,316.

Across the 14:24–14:55 refreshes, 25 new candidate paths contained 17 new unique files. The exact merge was 127,316 across 1,000 puzzles. At the 14:55 retrieval, Kaggle's Models page listed no models and the Discussion page exposed no readable posts. The score snapshot and input hashes are in evals/current-baseline.json and evals/public-audit-inputs.json.

## 2026-11-27 15:37 UTC refresh

- [Goodpjw — Triwalk Live Annealing, 127,310](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-310), run at 15:15 UTC, replayed validly across 1,000 puzzles. [Ishan Karnick — Frontier Programs, 127,310](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-310), run at 15:17 UTC, is byte-identical.
- Goodpjw's distinct `submission_live_merge.csv` also replayed at 127,310. [Viktor Barbarich — Value-Graph LNS, 127,311](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-311) replayed validly but did not beat the latest merge.
- The combined pool is 127,310, saving six instructions on `scored_0048`, `scored_0229`, `scored_0230`, and `scored_0606`. The manifest now pins 142 unique files across 196 paths, including 54 byte-identical duplicates.
- Kaggle's public leaderboard remained at 124,053 at 15:37 UTC, leaving a 3,257-instruction gap. The score snapshot is separate from local replay; no submission was made.
- Goodpjw's block-rebuild and shared-synthesis stages were tested on practice puzzles with no strict savings; pilot records are in `evals/`.

## 2026-11-27 16:09 UTC refresh

- [Goodpjw’s 127,294 Triwalk Live Annealing output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-294) replays validly across all 1,000 puzzles. The earlier [Goodpjw 127,296](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-296), [Ishan 127,296](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-296), and [Ozertuu 127,296](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-296) outputs also replay validly; Ishan’s bytes match Goodpjw’s live-merge artifact.
- [Sargis Khachatryan’s live-range compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor) replays at 127,295 and contributes one instruction below the preceding public merge. The combined pool now scores 127,294 over 1,000 puzzles, with 148 unique files across 203 candidate paths and 55 duplicate paths.
- Alex Chilton’s 16:02 UTC [Rudolph register allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) run returned no downloadable output file. The public leaderboard remained at 124,053 at 16:09 UTC; the local gap is 3,241. No submission was made.

## 2026-11-27 16:28 UTC refresh

- [Ozertuu’s 127,290 verified frontier](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-290), [Goodpjw’s 127,292 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-292), [Ishan’s 127,293 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-293), and [ELDLABL0’s structural-analysis output](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis) all replay validly across 1,000 puzzles.
- The merged pool is 127,290, four instructions below the prior 127,294 checkpoint. The manifest now pins 153 unique files across 208 candidate paths, with 55 duplicate paths listed separately. The output SHA-256 is EF6F455AADE01231A5FCE899C4D56CCBC09246733781396F0EC61806A279CF50.
- Kaggle’s public leaderboard remained at 124,053 at 16:28 UTC, leaving a 3,237-instruction local gap. No submission was made.

## 2026-11-27 17:11 UTC refresh

- [Goodpjw 127,267 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-267), [Ozertuu 127,268 verified frontier](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-268), [Ishan 127,269 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-269), [Elias 127,280 output](https://www.kaggle.com/code/b05204047elias/santa-2026-where-3-000-steps-hide-127-280), and ELDLABL0's 127,288 structural-analysis output all replay validly across 1,000 puzzles.
- The merged pool is 127,267, 23 instructions below the prior 127,290 checkpoint. The manifest now pins 159 unique files across 214 candidate paths, with 55 duplicate paths listed separately. The output SHA-256 is A0D847A789DC66F34CC570DF0CFA3119D7199AA9A054D443C7B37F3FD0D4F2C3.
- Kaggle's public leaderboard was 124,010 at 17:11 UTC, leaving a 3,257-instruction local gap. No submission was made.

## 2026-11-27 17:30 UTC refresh

- [Goodpjw’s 127,265 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-265) and its live-merge artifact both replay validly and are byte-identical.
- The merged pool is 127,265, two instructions below the prior 127,267 checkpoint. The manifest now pins 160 unique files across 216 candidate paths, with 56 duplicate paths listed separately. The output SHA-256 is 7806F37C9EC4563A59FB6312CBC0E7E6BCE872B42DD1220233D81CEB53104D80.
- Kaggle’s public leaderboard remained at 124,010 at 17:30 UTC, leaving a 3,255-instruction local gap. No submission was made.

## 2026-11-27 18:07 UTC refresh

- [Goodpjw’s 127,263 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-263), [Viktor’s 127,263 value-graph output](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-263), its animated counterpart, and ELDLABL0’s 127,264 structural-analysis output all replay validly across 1,000 puzzles.
- The merged pool is 127,263, two instructions below the prior 127,265 checkpoint. The manifest now pins 163 unique files across 221 candidate paths, with 58 duplicate paths listed separately. The output SHA-256 is 231D72BA7E6CE7E8CE6579C6B3E6C8811019664DEB2EBE87858D40F2AFA695AC.
- Kaggle’s public leaderboard remained at 124,010 at 18:07 UTC, leaving a 3,253-instruction local gap. No submission was made.

## 2026-11-27 18:21 UTC refresh

- [Goodpjw’s 127,240 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-240), [Ishan’s 127,240 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-240), ELDLABL0’s structural-analysis output, and [Elias’s 127,250 output](https://www.kaggle.com/code/b05204047elias/santa-2026-why-merging-hits-0-steps-127-250) all replay validly across 1,000 puzzles.
- The merged pool is 127,240, 23 instructions below the prior 127,263 checkpoint. The manifest now pins 167 unique files across 226 candidate paths, with 59 duplicate paths listed separately. The output SHA-256 is 5B3FCDC9A0E799A51F16329FAF466F7EB94D047004AE98EA6C813CA437268463.
- Kaggle’s public leaderboard remained at 124,010 at 18:21 UTC, leaving a 3,230-instruction local gap. No submission was made.


## 2026-11-27 19:18 UTC refresh

- [Goodpjw's 127,209 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-209), [Ishan's 127,209 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-209), [Ozertuu's 127,209 verified frontier](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-209), and [Elias's 127,222 output](https://www.kaggle.com/code/b05204047elias/santa-2026-why-merging-hits-0-steps-127-222) all replay validly across 1,000 puzzles.
- The merged pool is 127,209, 31 instructions below the prior 127,240 checkpoint. The manifest now pins 171 unique files across 231 candidate paths, with 60 duplicate paths listed separately. The output SHA-256 is 000C751A82FDDB7577A5B0BFC3C0511974C6F2CED315596971E369C28BBCD7E5.
- Kaggle's public leaderboard remained at 124,010 at 19:18 UTC, leaving a 3,199-instruction local gap. No submission was made.


## 2026-11-27 19:57 UTC refresh

- [Ishan's 127,206 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-206), [Ozertuu's 127,204 verified frontier](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-204), [Goodpjw's 127,207 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-207), [ELDLABL0's structural-analysis output](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis), and [Alex Chilton's Rudolph output](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) all replayed validly across 1,000 puzzles; Rishabh's output replayed at 127,213.
- The merged pool is 127,204, 5 instructions below the prior 127,209 checkpoint. The manifest now pins 177 unique files across 238 candidate paths, with 61 duplicate paths listed separately. The output SHA-256 is 089E0048700D50ECC15FB87BD1EDB2F590DD079ED3283D604A65963FACBE07FB.
- Kaggle's public leaderboard remained at 124,010 at 19:57 UTC, leaving a 3,194-instruction local gap. No submission was made.


## 2026-11-27 20:11 UTC refresh

- [Ozertuu's 127,199 verified frontier](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-199), [Ishan's 127,202 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-202), [Goodpjw's 127,202 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-202), and [Vignesh's CP-SAT DAG output](https://www.kaggle.com/code/vigneshsankar1962/santa-2026-free-order-cp-sat-dag-optimizer) all replayed validly across 1,000 puzzles.
- The merged pool is 127,199, 5 instructions below the prior 127,204 checkpoint. The manifest now pins 182 unique files across 243 candidate paths, with 61 duplicate paths listed separately. The output SHA-256 is 5C38E2DB297262E40DAE69C5B2E4B550B69E9EDF9235751E38F1EB054437F680.
- Kaggle's public leaderboard was 123,989 at 20:11 UTC, leaving a 3,210-instruction local gap. No submission was made.


## 2026-11-27 20:36 UTC refresh

- [Ozertuu's 127,192 verified frontier](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-192), [Ishan's 127,198 frontier](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-198), and [Goodpjw's 127,193 Triwalk output](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-193) all replayed validly across 1,000 puzzles.
- The merged pool is 127,192, 7 instructions below the prior 127,199 checkpoint. The manifest now pins 186 unique files across 247 candidate paths, with 61 duplicate paths listed separately. The output SHA-256 is B7E450848FC81CD0E8E56846258BAEE3FD2EB13D5FAC8337DA3F581102AE8DEF.
- Kaggle's public leaderboard remained at 123,989 at 20:36 UTC, leaving a 3,203-instruction local gap. No submission was made.


## 2026-11-27 21:09 UTC refresh

- [Ozertuu — Verified Frontier 127,189](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-189), run at 20:55:01 UTC; exact replay 127,189.
- [Ishan Karnick — Frontier Programs 127,189](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-189), run at 20:54:24 UTC; exact replay 127,189.
- [Goodpjw — Triwalk Live Annealing 127,189](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-189), run at 20:53:39 UTC; exact replay 127,189.
- [ELDLABL0 — Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis), run at 20:45:09 UTC; exact replay 127,191.
- [Lucifer19 — Elf Calculator X-Ray](https://www.kaggle.com/code/lucifer19/santa-2026-the-elf-calculator-x-ray), run at 20:42:21 UTC; complete portfolio exact replay 127,198; its anchor variants were retained for provenance and did not improve the merge.
- The merged pool is 127,189, 3 instructions below the prior 127,192 checkpoint. The manifest now pins 195 unique files across 258 candidate paths, with 63 duplicate paths listed separately. The output SHA-256 is 26E9E0C715DC39DE0F5CC84B2EA5CDACC2F882F241D0F7C80709ED5E9B47491B.
- Kaggle's public leaderboard was 123,983 at 21:09 UTC, leaving a 3,206-instruction local gap. No submission was made.


## 2026-11-27 21:52 UTC refresh

- [Ozertuu — Verified Frontier 127,181](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-181), run at 21:39:12 UTC; exact replay 127,181.
- [Goodpjw — Triwalk Live Annealing 127,181](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-181), run at 21:33:20 UTC; exact replay 127,181.
- [Ishan Karnick — Frontier Programs 127,184](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-184), run at 21:28:43 UTC; exact replay 127,184.
- [Avazaku — Live-Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor), run at 21:30:17 UTC; exact replay 127,183.
- [ELDLABL0 — Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis), run at 21:15:50 UTC; exact replay 127,186.
- [Hillside Collective — Open Frontier Verified](https://www.kaggle.com/code/hillsidecollective/hillside-open-frontier-verified), run at 21:16:34 UTC; exact replay 127,187.
- The merged pool is 127,181, 8 instructions below the prior 127,189 checkpoint. The manifest now pins 201 unique files across 265 candidate paths, with 64 duplicate paths listed separately. The output SHA-256 is 0FF3A1721ABD3FFADEEE9613798022C4956C36BD027B32236811BBBC25B82B7C.
- Kaggle's public leaderboard was 123,978 at 21:52 UTC, leaving a 3,203-instruction local gap. No submission was made.


## 2026-11-27 22:10 UTC refresh

- [Goodpjw — Triwalk Live Annealing 127,176](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-176), run at 22:05:00 UTC; exact replay 127,176.
- [Ishan Karnick — Frontier Programs 127,178](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-178), run at 22:02:58 UTC; exact replay 127,178.
- [ELDLABL0 — Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis), run at 21:49:48 UTC; exact replay 127,180.
- [Avazaku — Live-Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor), run at 21:45:23 UTC; exact replay 127,181.
- The merged pool is 127,176, 5 instructions below the prior 127,181 checkpoint. The manifest now pins 206 unique files across 270 candidate paths, with 64 duplicate paths listed separately. The output SHA-256 is 44B7C29FF80354BE956ACAD9948403E2CC804BAE547177F8AC5636CD4865EC53.
- Kaggle's public leaderboard was 123,974 at 22:10 UTC, leaving a 3,202-instruction local gap. No submission was made.
## 2026-11-27 22:53 UTC refresh

- [Ozertuu — Verified Frontier 127,167](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-127-167), run at 22:35:57 UTC; exact replay 127,167.
- [Goodpjw — Triwalk Live Annealing 127,170](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-170), run at 22:36:35 UTC; exact replays 127,170 and 127,169 for its two output artifacts.
- [Ishan Karnick — Frontier Programs 127,170](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-170), run at 22:37:33 UTC; exact replay 127,170.
- [ELDLABL0 — Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis), run at 22:44:56 UTC; exact replay 127,167.
- [Hanif Noer Rofiq — Verified Portfolio](https://www.kaggle.com/code/hanifnoerrofiq/santa-2026-elf-calculator-verified-portfolio), run at 22:45:01 UTC; exact replay 127,167.
- The merged pool is 127,167, 4 instructions below the prior 127,171 checkpoint. The manifest now pins 218 unique files across 283 candidate paths, with 65 duplicate paths listed separately. The output SHA-256 is 49D544996EFC1A55066FE7B3E5FC1259200DB04103B00AC168A22E8C3111D54A. Changes are scored_0153 (93 to 91), scored_0297 (112 to 111), and scored_0319 (203 to 202).
- Kaggle's public leaderboard was 123,955 at 22:53 UTC, leaving a 3,212-instruction local gap. No submission was made.

## 2026-11-29 17:41 UTC refresh

- [Ozertuu — Verified Frontier LB 126,601](https://www.kaggle.com/code/ozertuu/santa-2026-verified-frontier-lb-126-601) and [Goodpjw — Triwalk Live Annealing LB 126,601](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-126-601) were downloaded and replayed. Each complete output is valid at 126,601; their bytes are identical.
- Updated public datasets from [Ozertuu](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs), [Ishan Karnick](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Alex Chilton](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs), [Goodpjw](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Asterios Panoras](https://www.kaggle.com/datasets/asteriospanoras/santa-2026-elf-programs-and-experiments), [Yusuke Togashi](https://www.kaggle.com/datasets/yusuketogashi/santa-2026-frontier-history-pool), and [Hillside Collective](https://www.kaggle.com/datasets/hillsidecollective/hillside-santa-2026-frontier) were replayed. Additional lineage banks from Georgy Mamarin, Jtheyogi, Evgen Dvorkin, and Viktor Barbarich were valid but did not beat the merged frontier.
- The exact merge is recorded in [`evals/frontier-refresh-2026-11-29T1741Z.json`](../evals/frontier-refresh-2026-11-29T1741Z.json): 126,601 instructions, 310 unique inputs, 418 candidate paths, and output hash `5AB9450EADD4B1AC84C3A77F5EF0CAA6324BA5CC4E567FFA64D2D2C0FA797BDF`.

## 2026-11-29 18:53 UTC refresh

- The latest versions of [Alex Chilton](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs), [Asterios Panoras](https://www.kaggle.com/datasets/asteriospanoras/santa-2026-elf-programs-and-experiments), [Goodpjw](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Ishan Karnick](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Ozertuu](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs), [Yusuke Togashi](https://www.kaggle.com/datasets/yusuketogashi/santa-2026-frontier-history-pool), and [Hillside Collective](https://www.kaggle.com/datasets/hillsidecollective/hillside-santa-2026-frontier) were downloaded and replayed.
- The seven new complete candidate files were all valid. Goodpjw's `our_programs.csv` shortened `scored_0574` by two instructions; Alex's latest Rudolph file shortened `scored_0804` and `scored_0888` by one each.
- The exact merge is recorded in [`evals/frontier-refresh-2026-11-29T1853Z.json`](../evals/frontier-refresh-2026-11-29T1853Z.json): 126,597 instructions, 317 unique inputs, 429 candidate paths, and output hash `C62C4093FA5EC0431F83E580422AB379554E6F6C3E00D74B0F7D2C9295CD5AC9`.
- [Alexahern — Santa 2026 Benchmark v5 + v5.1 addendum](https://www.kaggle.com/datasets/alexahern/santa-2026-bench-v5) — research package downloaded 2026-12-03 12:45 UTC; no competition submission rows included. The addendum is useful for the 32,768 counting bound, tail-closure negative result, and register-wall target.


## 2026-12-03 post-frontier refresh

- [Mahdi — Santa 2026 Submission Harvest](https://www.kaggle.com/datasets/mahdiseddigh/santa-2026-submission-harvest) — dataset updated 2026-12-03 15:33 UTC; exact audit covered 159 complete SHA-256-unique portfolios and found no strict row below 125,229.
- [Alex Chilton — Rudolph the Red-Nosed Register Allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator), [Avazaku — Elf Calc Live-Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor), [Amer Sacirovic — Exact Replay Auditor](https://www.kaggle.com/code/amersacirovic/santa-2026-exact-replay-auditor-openamer), [Mahdi — Public Submission Merger](https://www.kaggle.com/code/mahdiseddigh/santa-2026-public-submission-merger), [ZhuRunda — Verified Frontier CF Audit](https://www.kaggle.com/code/zhurunda/santa-2026-verified-frontier-cf-audit), [Jinusun — Register Wall Atlas](https://www.kaggle.com/code/jinusun/santa-2026-lb-125-229-register-wall-atlas), and [Pablo Diego — Clean Frontier Family Audit](https://www.kaggle.com/code/pablodiegoo/santa-2026-clean-frontier-family-audit) — newest public kernel outputs audited with zero strict exact-valid updates.


## 2026-12-05 frontier refresh

- [Goodpjw — Santa 2026 Triwalk Live Annealing LB 125,176](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-125-176) — newest complete artifact; exact audit supplied 24 strict rows and lowered the merged portfolio to 125,176.
- [ByteTraveller — Santa 2026 125,177 Verified Frontier](https://www.kaggle.com/code/bytetraveller/santa-2026-125177-verified-frontier), [Asterios — 10 Hours Made 61% of the Savings](https://www.kaggle.com/code/asteriospanoras/santa-2026-10-hours-made-61-of-the-savings), [Jinusun — LB 125,177 Register Wall Atlas](https://www.kaggle.com/code/jinusun/santa-2026-lb-125-177-register-wall-atlas), [Ozertuu — SOTA Portfolio LB 125,177](https://www.kaggle.com/code/ozertuu/santa-2026-sota-portfolio-lb-125-177), and [Mirza Ishran — Shared-Value Rewrites](https://www.kaggle.com/code/mzishran/santa-2026-shared-value-rewrites) — complete lineage sources audited against 125,220; Goodpjw was the only strict contributor in this wave.


## 2026-12-06 frontier refresh

- [Alex Chilton — Rudolph the Red-Nosed Register Allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) — newest complete output; exact audit supplied 28 strict rows.
- [Goodpjw — Santa 2026 Triwalk Live Annealing LB 125,137](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-125-137), [Ozertuu — SOTA Portfolio LB 125,137](https://www.kaggle.com/code/ozertuu/santa-2026-sota-portfolio-lb-125-137), [Kindasomethin — Exact Portfolio Frontier 125,138](https://www.kaggle.com/code/kindasomethin/santa-2026-exact-portfolio-frontier-125138), [Jinusun — LB 125,138 Register Wall Atlas](https://www.kaggle.com/code/jinusun/santa-2026-lb-125-138-register-wall-atlas), [Victor Barbarich — Search Animated 125,139](https://www.kaggle.com/code/viktorbarbarich/search-animated-in-3blue1brown-style-125-139), [Jakiduy — SOTA Portfolio Merge 125,141](https://www.kaggle.com/code/jakiduy/santa-2026-sota-portfolio-merge-lb-125-141), and [Sharad9369 — v70 Triwalk 125,148](https://www.kaggle.com/code/sharad9369/santa-2026-v70-base-fork-triwalk-lb-125-148) — complete lineage sources audited in the same wave; Goodpjw supplied the remaining strict row.


## 2026-12-06 frontier 125,129

- [ELDLABL0 — Elf Calculato Structural Analysis](https://www.kaggle.com/code/eldlabl0/elf-calculato-structural-analysis) — latest complete output; exact audit supplied four strict rows.
- [Goodpjw — Santa 2026 Triwalk Live Annealing LB 125,129](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-125-129), [Ozertuu — SOTA Portfolio LB 125,130](https://www.kaggle.com/code/ozertuu/santa-2026-sota-portfolio-lb-125-130), [Jinusun — LB 125,130 Register Wall Atlas](https://www.kaggle.com/code/jinusun/santa-2026-lb-125-130-register-wall-atlas), [Kindasomethin — Exact Portfolio Frontier 125,132](https://www.kaggle.com/code/kindasomethin/santa-2026-exact-portfolio-frontier-125132), [Raunak Dey — Elf Calculator 125,132](https://www.kaggle.com/code/raunakdey07/santa-2026-elf-calculator-125132), and [Victor Barbarich — Search Animated 125,131](https://www.kaggle.com/code/viktorbarbarich/search-animated-in-3blue1brown-style-125-131) — complete lineage sources audited in the same wave.

## 2026-12-07 frontier 125,050

- [Alex Chilton — Santa 2026 Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) — refreshed dataset supplied two strict exact-valid rows: `scored_0179` 192→191 and `scored_0799` 217→216.
- [Kindasomethin — Santa 2026 Exact Portfolio Checkpoints](https://www.kaggle.com/datasets/kindasomethin/santa-2026-exact-portfolio-checkpoints), [Ishan Karnick — Santa 2026 Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Goodpjw — Santa 2026 DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), [Ozertuu — Santa 2026 Verified Programs](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs), and the refreshed public kernel family were audited as lineage inputs; only the two Rudolph rows were strict contributors in this wave.
- The exact-valid merge and Kaggle result are recorded in [`evals/live-refresh-20261208.json`](../evals/live-refresh-20261208.json); raw downloads stay outside Git under `work/`.

## 2026-12-07 frontier 125,048

- [Alex Chilton — Santa 2026 Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs) — later refreshes supplied `scored_0303` 190→189 and `scored_0328` 197→196.
- [Evgen Dvorkin — Santa 2026 Arithmetic Program Atlas](https://www.kaggle.com/datasets/evgendvorkin/santa-2026-arithmetic-program-atlas) and [Raunak Dey — Santa 2026 Solver](https://www.kaggle.com/datasets/raunakdey07/santa-2026-solver) were included in the post-frontier audit; the 406-file wave yielded no strict update beyond 125,048.
- The exact-valid merges, three Kaggle submissions, and the negative control are recorded in [`evals/live-refresh-20261208-final.json`](../evals/live-refresh-20261208-final.json); raw downloads stay outside Git under `work/`.

## 2026-12-22 Wave137–138

- [Alex Chilton — Rudolph the Red-Nosed Register Allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) — refreshed public output exact-audited in Wave138; nine strict one-instruction rows contributed to the 124,125 portfolio. Local output and hash evidence are in `evals/wave138-public-kernel-audit.json`.
- [Sidhaarth Shree — Santa 2026 Built From Scratch Synthesizer](https://www.kaggle.com/code/sidhaarthshree/santa-2026-built-from-scratch-synthesizer) — public warm-start/seedbank solver source recovered for a local 15-row LNS pilot. The Wave138 checkpoints are kept outside Git under `work/research-frontier/sidhaarth/`; the pilot's results are recorded in the Wave138 evaluation files.
- [Kaggle discussion 766739 — polished frontier search](https://www.kaggle.com/competitions/santa-2026/discussion/766739) — reports negative results for longer LNS, public-value CP-SAT recombination, and large public portfolio merges; recommends testing different intermediate-value sets.

## 2026-12-22 Wave139

- [Boruikang — Santa 2026 Live Intel Frontier](https://www.kaggle.com/code/boruikang/santa-2026-live-intel-frontier-lb-124-125) and [Alex Chilton — Rudolph the Red-Nosed Register Allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) — latest outputs exact-audited with no strict updates.
- [Ishan Karnick — Santa 2026 Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs) and [Boruikang — Santa 2026 Leaderboard and Baseline Intel](https://www.kaggle.com/datasets/boruikang/santa-2026-leaderboard-and-baseline-intel) — refreshed datasets; no shorter complete portfolio resulted.
- [Kaggle discussion 766739 — polished frontier search](https://www.kaggle.com/competitions/santa-2026/discussion/766739) — points to choosing different intermediate values after several same-basin approaches failed.
