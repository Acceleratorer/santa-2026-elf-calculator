# 2027-01-02 13:51 UTC — Wave267 frontier audit

- The best exact-valid frontier remains **123,231**; submission **60867296**
  remains COMPLETE at that score. Cong Lu leads at **117,976**; 5,256 further
  savings are needed to pass.
- Four fresh public CSVs exact-replayed valid and supplied zero strict updates.
  A 4–8 instruction cut-resynthesis search covered all 1,000 rows, found zero
  updates, and produced the same frontier hash.
- A CC0 lengths-only dataset sums to 123,140 and flags 73 rows / 91 operations
  of difference. It has no programs and served only as a target selector. The
  next pilot excludes 28 IDs overlapping unresolved row provenance.
- Evidence: `evals/wave267-summary.json`, `evals/wave267-public-refresh.json`,
  `evals/wave267-native-cut-resynthesis.json`, and
  `evals/wave267-target-cohort.json`.

# 2026-12-22 03:07 UTC — Wave133 best submission 60251812

- ByteTraveller's public verified portfolio supplied eight strict exact-valid row updates, saving 10 instructions and lowering the frontier from **124,155** to **124,145**.
- The exact peephole compactor found no further improvement. Full replay passed all 1,000 puzzles; SHA-256 `35918fe160bf178d422a5094126ef5feae6fa5c6a8cb3cc0f484f4c65f4cf403`.
- Kaggle submission **60251812** is COMPLETE at **124,145**, matching local replay. The 03:07 UTC leader `Isaiah @ Tufa Labs` is at **119,119**; the gap is **5,026** and 5,027 further instructions are needed to pass.
- Top 1 is not reached. Prize eligibility for reused public instruction sequences remains unresolved.
- Evidence: `evals/wave133-summary.json`, Wave133 audit reports, `evals/replay-20261222-wave133.json`, `evals/submission-60251812.json`, and `evals/leaderboard-refresh-20261222T0307Z.json`.

# 2026-12-21 08:02 UTC — Wave123 verified best-frontier submission 60207840

- Wave123 checked four refreshed public portfolios and three native search outputs; neither audit supplied a strict row improvement over 124,165.
- Exact replay passed all 1,000 puzzles at **124,165**, SHA-256 `36659d478756df43aa94b48e6a3b86202a74ee0e826af09f84c448f9e7c8d069`.
- User-authorized Kaggle submission **60207840** is COMPLETE at **124,165**, matching local replay. Current CLI leader `wata` is at **119,366**, a **4,799-instruction** gap; top 1 remains unreached.
- Evidence: `evals/wave123-audit.json`, `evals/wave123-native-audit.json`, `evals/replay-20261221-wave123.json`, `evals/submission-60207840.json`, and `evals/leaderboard-refresh-20261221T0802Z.json`.

# 2026-12-21 07:14 UTC — Wave122 submission 60206002

- Audited refreshed public portfolios against 124,175 and accepted ten strict one-instruction reductions. The final portfolio exact-replayed across all 1,000 puzzles at **124,165**; SHA-256 `36659d478756df43aa94b48e6a3b86202a74ee0e826af09f84c448f9e7c8d069`.
- Kaggle submission **60206002** is COMPLETE at **124,165**, matching local replay. Its candidate output came from Akib Shaikh's public competition notebook and lists five public source notebooks in metadata.
- The eligibility of reusing public instruction sequences for prizes remains unresolved in Kaggle discussion 766518. The submitted score is verified; prize eligibility is not claimed.
- Kaggle's leaderboard API returned 403, so this wave did not refresh the leaderboard.
- Evidence: `evals/wave122-kernels-audit.json`, `evals/wave122-ishank-audit.json`, `evals/replay-20261221-wave122.json`, and `evals/submission-60206002.json`.

# 2026-12-21 06:44 UTC — Wave121 full local search and submission 60204828

- `hcub_synth` emitted a 14,045-instruction program for `scored_0183`, exceeding the 4,096 instruction limit. A separate 60-second local search on `scored_0150` found no update.
- A checkpointed full portfolio pass ran `elfopt-latest.exe` on all 1,000 puzzles with 30 seconds per puzzle and 24 workers. It completed in 1,148.1 seconds, with zero errors and zero strict updates.
- The refreshed public Goodpjw kernel replayed at 124,174 and shortened `scored_0150` from 154 to 153. It was not included while a Kaggle discussion about eligibility for reusing public instruction sequences remains unresolved.
- Exact replay passed all 1,000 puzzles at **124,175**, SHA-256 `5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f`. Submission **60204828** is COMPLETE at the same public score.
- The 06:44 UTC CLI leaderboard has `wata` first at **119,366**, leaving a **4,809-instruction** gap; top 1 is not reached.
- Evidence: `evals/live-refresh-20261221-wave121.json`, `evals/replay-20261221-wave121.json`, `evals/submission-60204828.json`, and `evals/leaderboard-refresh-20261221T0644Z.json`.

# 2026-12-20 17:02 UTC — Waves117–119 fresh-source negative audits

- Wave117 checked the Cut & Regrow and POLARIS GPU Surgeon outputs. Wave118 checked Ishank's dataset updated at 16:36 UTC. Wave119 refreshed Alex, Georgy, Leo, and Borui datasets; seven unique complete CSVs were found, and Georgy's duplicate-ID bank was skipped.
- All **13** candidate and merged CSVs exact-replayed as valid across 1,000 puzzles. Current complete portfolios remained at **124,175**; older Leo snapshots scored 125,024, 132,236, and 135,916. There were **0 strict row updates**.
- No new submission was made. Kaggle submission **60174474** remains COMPLETE at 124,175.
- The 17:02 UTC CLI leader is `wata` at **119,366**, leaving a **4,809-instruction** gap.
- Sources: [Cut & Regrow](https://www.kaggle.com/code/leoprovorov/cut-regrow-value-set-search-santa-2026), [POLARIS GPU Surgeon](https://www.kaggle.com/code/superduperspacezebra/santa-2026-polaris-gpu-surgeon-lb-124-175), [Ishank programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), [Alex Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs), [Georgy lineages](https://www.kaggle.com/datasets/georgymamarin/santa-2026-two-program-lineages), [Leo Ice and Fire programs](https://www.kaggle.com/datasets/leoprovorov/santa-2026-ice-and-fire-programs), and [Borui live intel](https://www.kaggle.com/datasets/boruikang/santa-2026-leaderboard-and-baseline-intel).
- Evidence: `evals/live-refresh-20261220-wave117.json`, `evals/live-refresh-20261220-wave118.json`, `evals/live-refresh-20261220-wave119.json`, `evals/replay-20261220-waves117-119.json`, and `evals/leaderboard-refresh-20261220T1702Z.json`.

# 2026-12-20 16:44 UTC — Wave116 fresh-fork negative audit

- Five fresh CSV outputs from Sharad9369's BoruiKang, Gamerd Singhvi, HyperWalk, Jinusun, and Ozertuu forks were audited against the 124,175 frontier.
- All five candidates and the rebuilt merge exact-replayed as valid across 1,000 puzzles at **124,175**. There were **0 strict row updates**; the merged output is byte-identical to the frontier.
- No new submission was made. Kaggle submission **60174474** remains COMPLETE at **124,175**.
- The 16:44 UTC leaderboard still has `wata` at **119,366**, leaving a **4,809-instruction** gap; top 1 is not reached.
- Sources: [BoruiKang](https://www.kaggle.com/code/sharad9369/santa-2026-v213-boruikang-fork), [Gamerd Singhvi](https://www.kaggle.com/code/sharad9369/santa-2026-v213-gamerdsinghvi-fork), [HyperWalk](https://www.kaggle.com/code/sharad9369/santa-2026-v213-hyperwalk-fork), [Jinusun](https://www.kaggle.com/code/sharad9369/santa-2026-v213-jinusun-fork), and [Ozertuu](https://www.kaggle.com/code/sharad9369/santa-2026-v213-ozertuu-fork).
- Evidence: `evals/live-refresh-20261220-wave116.json`, `evals/replay-20261220-wave116.json`, and `evals/leaderboard-refresh-20261220T1644Z.json`.

# 2026-12-20 16:24 UTC — Wave115 best-frontier submissions

- Waves113–114 found no strict row update over the exact-valid **124,175** frontier. Wave113 audited two unique complete CSVs; Wave114 audited two unique complete CSVs and length-prefiltered 23,721 Ghazaros pool programs.
- Replayed the Wave114 merged CSV across all 1,000 scored puzzles: valid, **124,175** instructions, SHA-256 `5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f`.
- Two concurrent best-frontier submissions, **60174454** and **60174474**, both completed at **124,175**. The second is the latest Kaggle submission; both use identical bytes.
- The 16:24 UTC CLI leaderboard leader is `wata` at **119,366**; the gap is **4,809** instructions, so at least 4,810 must be removed to pass. Top 1 remains unreached.
- Official scoring: [Kaggle evaluation rules](https://www.kaggle.com/competitions/santa-2026/overview/evaluation); live source: [Kaggle leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard).
- Evidence: `evals/live-refresh-20261220-wave113.json`, `evals/live-refresh-20261220-wave114.json`, `evals/ghazaros-pool-audit-20261220-wave114.json`, `evals/replay-20261220-wave115.json`, both submission records, and `evals/leaderboard-refresh-20261220T1624Z.json`.

# 2026-12-20 07:55 UTC — Wave96 frontier, Wave97 negative check, submission 60155747

- Wave96 audited 13 distinct public CSV outputs and accepted 17 strict rows, lowering the verified frontier to **124,180**. Exact replay passed all 1,000 puzzles; SHA-256 `05f04585a89117d9a18d33acbfbac60f92e08ceb8e21da41a3ff1e6045e1877c`.
- Kaggle submission **60155747** is COMPLETE at **124,180**, matching replay.
- Wave97 checked six more fresh outputs and found no strict update. Two newest public kernels were still running.
- The live leader `wata` is at **119,366**, a **4,814-instruction** gap; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261220-wave96.json`, `evals/replay-20261220-wave96.json`, `evals/live-refresh-20261220-wave97.json`, `evals/submission-60155747.json`, and `evals/leaderboard-refresh-20261220T0755Z.json`.

# 2026-12-20 07:39 UTC — Wave95 frontier and submission 60129745

- Six unique public CSV artifacts supplied one strict exact-valid update: `scored_0934` 132→131. The frontier reached **124,198**.
- A 300-second native pass on the five rows named in the unreproduced 124,191 notebook found no strict improvements. Exact replay passed all 1,000 puzzles; the frontier hash is `85aac69a64d4e1535cc589c36756b4036f26dc2429b5e89aa428bf9ac29d051f`.
- Kaggle submission **60129745** is COMPLETE at **124,198**, matching replay.
- The refreshed CLI leader `wata` is at **119,366**, leaving a **4,832-instruction** gap; top 1 is not reached.
- Evidence: `evals/live-refresh-20261220-wave95.json`, `evals/native-optimizer-20261220-wave95.json`, `evals/replay-20261220-wave95.json`, `evals/submission-60129745.json`, and `evals/leaderboard-refresh-20261220T0739Z.json`.

## 2026-12-19 19:16 UTC — wave94 Triwalk pilot and best resubmission 60128561

- The MIT Triwalk engine was run on the 80 longest rows. The Windows debug build returned 80 valid candidates, but there were zero strict row updates; panel total stayed 18,839. Optimized MinGW builds crashed in `rebuild_single_target`, so they were not used for the full panel.
- Exact replay passed the unchanged 1,000-row frontier at **124,199**, SHA-256 `0e0a39c780c469288363c73372529a2a5f141476337c5efe9694790d3af7afc8`.
- Per user request, Kaggle submission **60128561** is COMPLETE at **124,199**. The leader `wata` remains at **119,490**, leaving a **4,709-instruction** gap; top 1 is not reached.
- Evidence: `evals/triwalk-pilot-20261219-wave94.json`, `evals/replay-20261219-wave94.json`, `evals/submission-60128561.json`, and `evals/leaderboard-refresh-20261219T1916Z.json`.

## 2026-12-19 14:44 UTC — wave88 frontier and submission 60117862

- The complete public refresh and dataset audit scanned 23 unique CSV artifacts against the **124,204** Wave87 frontier: ten kernel outputs, twelve dataset/frontier sources, and the intermediate Wave88 merge. Dennis's portfolio shortened `scored_0694` from 140 to 139; the other candidates, including the HyperWalk output, supplied no strict update.
- The Georgy bank contains duplicate puzzle IDs and was skipped by the standard merger; a separate 2,795-row scan found no shorter valid or invalid rows. The merged output exact-replayed at **124,203** across 1,000 puzzles.
- Kaggle submission **60117862** is COMPLETE at **124,203**, matching local replay and SHA-256 `6ade98a8393b0a1e6937446bd4716c0473d0faeb39933bc2d4a30bd5e8e48d69`.
- The current CLI leaderboard puts `wata` first at **119,490**, leaving a **4,713-instruction** gap; top 1 is not reached.
- Evidence: `evals/live-refresh-20261219-wave88.json`, `evals/live-refresh-20261219-wave88-all.json`, `evals/georgy-bank-row-audit-20261219-wave88.json`, `evals/submission-60117862.json`, and `evals/leaderboard-refresh-20261219T1444Z.json`.

## 2026-12-19 13:34 UTC — wave86 refreshed-kernel negative audit

- Two unique refreshed kernel portfolios were checked against the then-current **124,206** frontier. Both contained no strict row improvement; the output remained exact-valid and byte-identical, so no submission was made.
- Evidence: `evals/live-refresh-20261219-wave86-kernels.json`.

## 2026-12-19 13:14 UTC — wave85 post-submission negative control

- Six newer complete kernel portfolios were exact-audited against the
  **124,206** Wave84 frontier. All rows were valid; there were **0 strict row
  updates**, so the output remained byte-identical and no duplicate submission
  was made.
- The Georgy lineage bank row scan covered 2,795 rows across 985 puzzle IDs;
  it found no shorter valid or invalid row. The 23,721-program Ghazaros pool
  had no candidate shorter than the selected frontier rows in a length-only
  prefilter, so no exact validation was needed for that pool.
- Kaggle still shows `wata` first at **119,490**, leaving **4,716** instructions.
- Evidence: `evals/live-refresh-20261219-wave85-kernels.json`,
  `evals/georgy-bank-row-audit-20261219-wave85.json`,
  `evals/ghazaros-pool-length-audit-20261219-wave84.json`, and
  `evals/leaderboard-refresh-20261219T1314Z.json`.

## 2026-12-19 12:57 UTC — wave84 frontier and submission 60114040

- The expanded audit scanned 20 unique candidate CSVs from the refreshed
  wave84 kernel and dataset bundles. It found one strict exact-valid reduction:
  `scored_0040` 161→160. One Georgy lineage-bank CSV was skipped because its
  duplicate puzzle IDs do not match the submission format; zero invalid
  shorter rows were accepted.
- Exact evaluation passed all 1,000 scored puzzles at **124,206** instructions.
  Output SHA-256: `8a262fdccf660ebc91930e9268f29c71b19195cf9cf39febf778b176e6a027c4`.
- Kaggle submission **60114040** returned COMPLETE at **124,206**, matching
  local replay. The current CLI leaderboard has `wata` first at **119,490**, a
  **4,716-instruction** gap; top 1 is not reached.
- Evidence: `evals/live-refresh-20261219-wave84-full.json`,
  `evals/replay-20261219-wave84.json`, `evals/submission-60114040.json`, and
  `evals/leaderboard-refresh-20261219T1300Z.json`.

## 2026-12-19 12:19 UTC — wave83 verified best-frontier submission 60112477

- The native Goodpjw optimizer was launched on the 300 longest programs with 16 workers, three construction attempts, and 25 seconds of local search per puzzle. All workers remained active after 25 minutes, so the run was interrupted; it produced no complete candidate CSV and no accepted native changes.
- Exact replay of the Wave82 frontier passed all 1,000 puzzles at **124,207** instructions; SHA-256 `b4c6b0c0613d4a613b1b399096e18f1ff4f9d4a1c845213697550a2102f82afa`.
- Authorized submission **60112477** returned COMPLETE at **124,207**, matching replay. It duplicates the previous best submission **60111108**.
- The refreshed CLI leaderboard keeps `wata` first at **119,490**, a **4,717-instruction** gap. Top 1 is not reached.
- Evidence: `evals/native-optimizer-20261219-wave83.json`, `evals/submission-60112477.json`, and `evals/live-refresh-20261219-wave82-final.json`.

## 2026-12-19 11:50 UTC — wave82 public refresh and frontier 60111108

- The 21-portfolio candidate audit supplied one strict valid reduction: `scored_0934` 133→132.
- The merged frontier exact-replayed at **124,207** across 1,000 puzzles; SHA-256 `b4c6b0c0613d4a613b1b399096e18f1ff4f9d4a1c845213697550a2102f82afa`.
- Kaggle submission **60111108** is COMPLETE at **124,207**. The current public leader at the next check was `wata` at **119,490**.
- Evidence: `evals/live-refresh-20261219-wave82.json`, `evals/live-refresh-20261219-wave82-final.json`, and `evals/ghazaros-pool-audit-20261219-wave82.json`.

## 2026-12-19 07:54 UTC — wave75 frontier and submission 60100893

Wave75’s refreshed public portfolios supplied **52 strict exact-valid row
reductions**, lowering the local total from 124,309 to **124,214**. The
2,831-row Georgy bank audit, 23,721-program Ghazaros pool audit, six fresh
wave76 artifacts, and the native 30-second pass on 250 puzzles supplied no
further changes. Exact replay passed all 1,000 rows. Kaggle submission
60100893 returned COMPLETE at **124,214**. The current CLI top 1 is wata at
**119,490**, leaving a **4,724-instruction** gap.

Evidence: evals/live-refresh-20261219-wave75-full.json,
evals/georgy-bank-row-audit-20261219-wave75.json,
evals/ghazaros-pool-audit-20261219-wave75.json,
evals/live-refresh-20261219-wave76.json,
evals/native-elfopt-20261219-wave76.json,
evals/replay-20261219-wave76.json,
evals/submission-60100893.json, and evals/leaderboard-refresh-20261219T0754Z.json.

## 2026-12-18 22:34 UTC — best-frontier resubmission 60081036

- Wave71 audited 17 unique complete portfolios; all accepted rows were valid and supplied 0 strict updates over the 124,309 frontier.
- Exact replay passed all 1,000 rows; SHA-256 remained `7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.
- Submitted Kaggle **60081036**; status is COMPLETE and public score is **124,309**, matching local replay. This is an authorized duplicate of **60080091**.
- The 22:34 UTC CLI leaderboard keeps `wata` first at **119,490**, a verified gap of **4,819** instructions.
- Evidence: `evals/submission-60081036.json`, `evals/live-refresh-20261219-wave71-all.json`, and `evals/leaderboard-refresh-20261218T2234Z.json`.

## 2026-12-18 21:48 UTC — final best-frontier resubmission 60080091

- Replayed the exact-valid 124,309 frontier across all 1,000 scored puzzles after wave70; SHA-256 remained `7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.
- Submitted Kaggle **60080091**; status is COMPLETE and public score is **124,309**, matching exact replay. This is an authorized duplicate of **60079412**.
- The 21:48 UTC CLI leaderboard snapshot keeps `wata` first at **119,490**, a verified gap of **4,819** instructions.
- Evidence: `evals/submission-60080091.json`, `evals/leaderboard-refresh-20261218T2148Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 21:44 UTC — wave70 worker negative control

- The completed Ghazaros worker ran two 21-puzzle shards for 1,800 seconds per puzzle; `results.jsonl` recorded zero gains and the improved CSV contained no rows.
- Exact audit preserved the valid, byte-identical **124,309** frontier; no duplicate Kaggle submission was made.
- Evidence: `evals/live-refresh-20261219-wave70.json` and `work/refresh-20261219-live/wave70/kernels/ghazarosbarseghyan91__santa-2026-worker-1/out/results.jsonl`.

## 2026-12-18 21:26 UTC — wave69 negative control

- Two newly refreshed public portfolios were exact-audited against the **124,309** frontier.
- Both candidate files were valid and supplied **0 strict row updates**; the output stayed byte-identical and no duplicate Kaggle submission was made.
- Evidence: `evals/live-refresh-20261219-wave69.json` and `evals/current-baseline.json`.

## 2026-12-18 21:08 UTC — wave68 negative control

- Seven newly updated public kernels and five newly updated datasets were exact-audited against the **124,309** frontier; nine complete portfolios supplied **0 strict row updates**.
- All accepted rows were valid; the output stayed byte-identical and no duplicate Kaggle submission was made.
- Ghazaros's worker remained `RUNNING` with no downloadable output; its refreshed `kg-state` best total was 124,310.
- Evidence: `evals/live-refresh-20261219-wave68.json` and `evals/current-baseline.json`.

## 2026-12-18 20:55 UTC — native worker-shard negative control

- The local `elfopt-goodpjw16.exe` pass ran for 300 seconds per puzzle on the 21 IDs assigned to the pending Ghazaros `tw_cycles` shard, with eight workers.
- Exact replay passed all 1,000 rows at **124,309** and supplied **0 strict updates**; the output hash matched the frontier byte-for-byte.
- No duplicate Kaggle submission was made. Evidence: `evals/native-elfopt-20261219-wave67-worker-slot1.json`.

## 2026-12-18 20:35 UTC — wave67 negative control

- Three newly updated public kernels and one newly updated dataset were exact-audited against the **124,309** frontier; four complete portfolios supplied **0 strict row updates**.
- All accepted rows were valid; the output stayed byte-identical and no duplicate Kaggle submission was made.
- The Ghazaros worker remained pending with no downloadable output.
- Evidence: `evals/live-refresh-20261219-wave67.json` and `evals/current-baseline.json`.

## 2026-12-18 20:26 UTC — wave66 frontier and submission 60077980

- The fresh public wave supplied `scored_0045` (145→144) and `scored_0055` (71→69), lowering the exact-valid frontier from **124,312** to **124,309**.
- Exact replay passed all 1,000 rows; output SHA-256 is `7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.
- Kaggle submission **60077980** completed at public score **124,309**, matching local replay.
- The 20:26 UTC leaderboard still has `wata` at **119,490**, leaving a verified gap of **4,819** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261219-wave66.json`, `evals/submission-60077980.json`, `evals/leaderboard-refresh-20261218T2026Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 20:24 UTC — native elfopt wave65 negative control

- The native `elfopt-goodpjw16.exe` pass ran on the 250 longest programs for 30 seconds per puzzle with eight workers.
- Exact replay passed all 1,000 rows at **124,312** and supplied **0 strict updates**; the output hash matched the frontier byte-for-byte.
- No duplicate Kaggle submission was made. Evidence: `evals/native-elfopt-20261219-wave65.json`.

## 2026-12-18 19:48 UTC — wave65 pool refresh negative control

- Two newly updated public kernels and two newly updated datasets were exact-audited against the **124,312** frontier; four complete portfolios supplied **0 strict row updates**.
- Ghazaros's new `pool.json` was scanned across all 1,000 puzzle candidate lists; it supplied **0 valid shorter rows** and no invalid shorter rows.
- The output stayed byte-identical at 124,312, so no duplicate Kaggle submission was made. The Ghazaros worker remained pending.
- The 20:00 UTC leaderboard snapshot still puts `wata` first at **119,490**, leaving a verified gap of **4,822** instructions.
- Evidence: `evals/live-refresh-20261219-wave65.json`, `evals/leaderboard-refresh-20261218T2000Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 19:35 UTC — wave64 negative control

- The new Akib register-analysis output supplied **0 strict updates** against the 124,312 frontier.
- The built-in `prune_redundant_target_branches` optimizer ran across all 1,000 puzzles and also supplied **0 strict updates**.
- The output stayed byte-identical at 124,312; one Ghazaros worker remained pending and no duplicate Kaggle submission was made. Evidence: `evals/live-refresh-20261219-wave64.json` and `evals/current-baseline.json`.

## 2026-12-18 19:22 UTC — wave63 negative control

- Ten fresh outputs from Sharad v167 forks and new search kernels were exact-audited against the **124,312** frontier; all accepted rows were valid and supplied **0 strict updates**.
- The output stayed byte-identical at 124,312; one Ghazaros worker kernel was still running at audit time, and no duplicate submission was made.
- Evidence: `evals/live-refresh-20261219-wave63.json` and `evals/current-baseline.json`.

## 2026-12-18 19:04 UTC — wave62 negative control

- Eight fresh public candidate outputs were exact-audited against the **124,312** wave60 frontier; all accepted rows were valid and supplied **0 strict updates**.
- A native `elfopt-goodpjw16.exe` run over the 250 longest rows at 15 seconds per puzzle with eight workers also supplied **0 strict updates**.
- The output stayed byte-identical at 124,312; no duplicate Kaggle submission was made. Evidence: `evals/live-refresh-20261219-wave62.json` and `evals/current-baseline.json`.

## 2026-12-18 18:33 UTC — wave61 negative control

- Twenty fresh candidate files were exact-audited against the **124,312** wave60 frontier.
- All accepted rows were valid; the audit supplied **0 strict updates** and kept the output byte-identical at 124,312.
- No duplicate Kaggle submission was made. Evidence: `evals/live-refresh-20261219-wave61.json` and `evals/current-baseline.json`.

## 2026-12-18 18:19 UTC — wave60 frontier and submission 60074289

- The refreshed public pool supplied two strict exact-valid reductions: `scored_0576` (152→151) and `scored_0760` (97→96), lowering the frontier from **124,314** to **124,312**.
- Exact replay passed all 1,000 rows. Output SHA-256: `9118d94c50cb67d78855c9185206f6a2fdefe861bd0fd877c258c1334cd2419f`.
- Kaggle submission **60074289** completed at public score **124,312**, matching local replay.
- The fresh CLI leaderboard has `wata` at **119,490** and `67` at **119,500**, leaving a verified gap of **4,822** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261219-wave60.json`, `evals/submission-60074289.json`, `evals/leaderboard-refresh-20261218T1819Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 17:25 UTC — wave59 frontier and submission 60072352

- Dennis's public program portfolio supplied `scored_0105` (139→138), lowering the exact-valid frontier from **124,315** to **124,314**.
- Exact replay passed all 1,000 rows. Output SHA-256: `810959d5b769e50ccfd517aeea314de30990e8b878341e43fbceff079adfdfb7`.
- Kaggle submission **60072352** completed at public score **124,314**, matching local replay.
- The fresh CLI leaderboard has `wata` at **119,490** and `67` at **119,500**, leaving a verified gap of **4,824** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave59.json`, `evals/leaderboard-refresh-20261218T1725Z.json`, and `evals/current-baseline.json`.

## 2026-12-16 12:03 UTC — wave31 retry frontier and submission

Ten previously timed-out Kaggle sources were retried successfully. Twelve SHA-256-unique complete portfolios were exact-audited; two partial or incomplete files were skipped, no invalid candidate rows were accepted, and Leoprovorov's cut-regrow output supplied `scored_0248` (161→160) and `scored_0413` (142→139). The frontier fell from 124,448 to **124,444**. Exact replay passed all 1,000 rows, and Kaggle submission **59959563** returned **124,444** with status COMPLETE. The downloaded leaderboard snapshot reports `wata` at **119,786**, leaving a verified gap of **4,658 instructions**. The 500-puzzle native triwalk and elfopt controls were valid but found zero strict rows. Evidence: [`live-refresh-20261216-wave31.json`](../evals/live-refresh-20261216-wave31.json), [`leaderboard-refresh-20261216T1203Z.json`](../evals/leaderboard-refresh-20261216T1203Z.json), and [`current-baseline.json`](../evals/current-baseline.json).

## 2026-12-16 02:46 UTC — wave30 frontier and submission

The wave30 Kaggle refresh changed 89 kernel listings and 19 dataset listings. Forty-five SHA-256-unique complete candidate files were exact-audited; 17 partial, duplicate-ID, or incomplete files were skipped, no invalid candidate rows were accepted, and nine strict exact-valid reductions lowered the frontier from 124,461 to **124,448**. Alex Chilton supplied eight rows and Ozertuu supplied one. Exact replay passed all 1,000 rows, and Kaggle submission **59945483** returned **124,448** with status COMPLETE. The downloaded leaderboard snapshot reports `67` at **119,800**, leaving a verified gap of **4,648 instructions**. Evidence: [`live-refresh-20261216-wave30.json`](../evals/live-refresh-20261216-wave30.json), [`leaderboard-refresh-20261216T0246Z.json`](../evals/leaderboard-refresh-20261216T0246Z.json), and [`current-baseline.json`](../evals/current-baseline.json).

## 2026-12-15 12:43 UTC — wave29 frontier and submission

The wave29 Kaggle refresh supplied 16 changed kernels and 14 changed datasets. Forty SHA-256-unique complete portfolios were exact-audited; 31 partial, duplicate-ID, or incomplete files were skipped, no invalid candidate rows were accepted, and Alex Chilton's refreshed Rudolph dataset supplied five strict exact-valid reductions. The frontier fell from 124,466 to **124,461**. Exact replay passed all 1,000 rows, and Kaggle submission **59912960** returned **124,461** with status COMPLETE. The downloaded leaderboard snapshot reports `67` at **119,800**, leaving a verified gap of **4,661 instructions**. Evidence: [`live-refresh-20261215-wave29.json`](../evals/live-refresh-20261215-wave29.json), [`leaderboard-refresh-20261215T1243Z.json`](../evals/leaderboard-refresh-20261215T1243Z.json), and [`current-baseline.json`](../evals/current-baseline.json).

## 2026-12-14 17:24 UTC — wave28 frontier and submission

- The wave28 refresh found 13 changed kernels and 9 changed datasets; 18 unique complete candidate files were audited. All selected rows were valid. Alex Chilton's refreshed Rudolph output supplied `scored_0096` (161→160), lowering the frontier from 124,467 to **124,466**.
- Exact replay passed all 1,000 rows at **124,466**. Kaggle submission **59879492** returned **124,466** and is COMPLETE.
- The downloaded leaderboard snapshot reports `67` at **120,200**, leaving a verified gap of **4,266 instructions**; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261214-wave28.json`, `evals/leaderboard-refresh-20261214T1724Z.json`, and raw wave28 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-14 15:21 UTC — wave27 negative control

- The wave27 refresh found 2 changed kernels and 2 changed datasets; 2 unique complete candidate files were audited. All selected rows were valid and 0 strict updates beat the 124,467 frontier.
- The rebuilt output was valid and byte-identical to wave25 at SHA-256 `16D32CF1C8DC1EA07FDEED23A559122B18B6BA5FA1FFB25B532F609477A38D92`. Existing submission `59869457` already matches, so no duplicate submission was made.
- Evidence: `evals/live-refresh-20261214-wave27-negative.json` and raw wave27 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-14 14:50 UTC — wave26 negative control

- The wave26 refresh found 15 changed kernels and 8 changed datasets; 14 unique complete candidate files were audited. One malformed or partial file was skipped, no invalid candidate rows were accepted, and 0 strict updates beat the 124,467 frontier.
- The rebuilt output was valid and byte-identical to wave25 at SHA-256 `16D32CF1C8DC1EA07FDEED23A559122B18B6BA5FA1FFB25B532F609477A38D92`. Existing submission `59869457` already matches, so no duplicate submission was made.
- Evidence: `evals/live-refresh-20261214-wave26-negative.json` and raw wave26 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-14 13:35 UTC — wave25 frontier and submission

- The wave25 refresh found 33 changed kernels and 20 changed datasets; 43 unique complete candidate files were audited. One malformed or partial file was skipped and no invalid candidate rows were accepted. Alex Chilton's refreshed Rudolph output supplied `scored_0744` (261→260), lowering the frontier from 124,468 to **124,467**.
- Exact replay passed all 1,000 rows at **124,467**. Kaggle submission **59869457** returned **124,467** and is COMPLETE.
- The downloaded leaderboard snapshot reports `67` at **120,300**, leaving a verified gap of **4,167 instructions**; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261214-wave25.json`, `evals/leaderboard-refresh-20261214T1335Z.json`, and raw wave25 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-14 12:02 UTC — wave24 frontier and best submission

- The wave24 refresh found 4 changed kernels and 4 changed datasets; 7 unique complete candidate files were audited and one malformed or partial file was skipped. All selected rows were valid, with 24 strict updates lowering the frontier from 124,502 to **124,468**.
- Exact replay passed all 1,000 rows at **124,468**. Kaggle submission **59865499** returned **124,468** and is COMPLETE.
- The downloaded leaderboard snapshot reports `67` at **120,300**, leaving a verified gap of **4,168 instructions**; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261214-wave24.json`, `evals/leaderboard-refresh-20261214T0843Z.json`, and raw wave24 artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-07 20:25 UTC — frontier 125,048

- The next public wave was exact-audited against 125,049 and supplied one strict Rudolph reduction: `scored_0328` 197→196.
- Exact replay passed all 1,000 scored puzzles at **125,048**. Output SHA-256: `dd196bb7291e1e1ef4888f07c234759a2f32813d196c64b2ea145396a68bc956`.
- Kaggle submission **59508646** returned **125,048**, matching local replay. The public leader snapshot is Smart Santa at **122,535**, leaving a **2,513-instruction** gap.

## 2026-12-07 20:03 UTC — frontier 125,049

- The Rudolph refresh supplied one strict reduction: `scored_0303` 190→189.
- Exact replay and Kaggle submission **59508050** both returned **125,049**.

## 2026-12-07 20:25 UTC — post-frontier negative control

- A later 406-file wave, including the newest arithmetic-atlas and solver outputs, was exact-valid and yielded **0 strict updates** over 125,048.
- No duplicate submission was made. Evidence: `evals/live-refresh-20261208-final.json` and ignored `work/refresh-20261208-live/audit-wave4.json`.

## 2026-12-07 19:00 UTC — frontier 125,050

- Refreshed 15 public kernel runs and 12 updated datasets published after the 125,052 checkpoint; 75 SHA-256-unique candidate files were audited.
- Alex Chilton's Rudolph dataset supplied two strict exact-valid reductions: `scored_0179` 192→191 and `scored_0799` 217→216. No candidate rows were invalid.
- Exact replay passed all 1,000 scored puzzles at **125,050**. Output SHA-256: `8112688637229c48da933a8fb6fb532972893a01d917fe46ee6de75f352fb8e1`.
- Kaggle submission **59505725** returned **125,050**, matching local replay. The public leader snapshot is Smart Santa at **122,538**, leaving a **2,512-instruction** gap; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261208.json`; raw listings and downloads remain ignored under `work/refresh-20261208-live/`.

## 2026-12-03 register-aware `scored_0129` probe

- Audited the 255-value DAG and confirmed the supplied order reaches a 49-register wall.
- Ran 20,000 bounded randomized topological list schedules with exact validation; 0 valid 48-register candidates and 0 strict row updates.
- No Kaggle submission was made. Evidence: `evals/register-aware-0129-negative-20261203.json`.

## 2026-12-03 — post-125230 artifact and benchmark audit

- Audited four newly run complete Kaggle portfolios from Elias, Mahdi, Ozertuu, and Ishan against 125,230.
- All selected rows were valid; **0 invalid candidate rows** and **0 strict row updates**. The rebuilt output stayed byte-identical at 125,230 (SHA-256 `1ba26f27633ff6c34bd059fb754ba06dcc98646f7dbb025b0c1d376b946a4bf7`).
- Downloaded Alexahern benchmark v5.1 for research only. Its useful conclusion is that the named tail `(0,4)/(0,3)` class is measured-closed at 6–8; the remaining actionable opening is register-aware search, including the 255-value/49-register `scored_0129` case.
- No duplicate submission was made. Evidence: `evals/harvest-20261203T1245Z.json`.

## 2026-12-03 — Triwalk refresh to 125,230

- Audited four SHA-256-unique complete candidate portfolios against the exact-valid 125,231 frontier.
- Goodpjw's Triwalk output supplied one strict exact-valid reduction: `scored_0558` 105→104.
- Independent replay passed all 1,000 rows at **125,230 instructions**; output SHA-256 is `1ba26f27633ff6c34bd059fb754ba06dcc98646f7dbb025b0c1d376b946a4bf7`.
- Kaggle submission **59301760** completed at public score **125,230**, matching exact replay.
- The 12:30 UTC Kaggle CLI snapshot remains `Smart Santa 🎅` 122,651, `ghostmaxxx` 122,652, and `wata` 123,206; the verified gap is 2,579 and top 1 remains unreached.
- Evidence: `evals/harvest-20261203T1211Z.json` and `evals/leaderboard-refresh-20261203T1230Z.json`.

## 2026-12-03 — Atakan v16 practice win, scored negative control

- Compiled the newer Atakan v16 multiplier frontier source and replayed it exactly.
- The full 200-puzzle practice portfolio improved from **32,649 to 32,532**: 72 strict exact-valid row reductions and 117 saved instructions.
- The scored 1,000-puzzle replay stayed exact-valid at **125,233** and was byte-identical to the current parent, so no duplicate Kaggle submission was made.
- Style 11, style 13, coalition style 12, and four alternate salts produced no additional probe savings.
- Evidence: `evals/atakan-v16-practice-scored-20261204.json` and `milestones/2026-12-03-atakan-v16-negative.md`.

## 2026-12-02 — post-125233 rerun negative control

- Audited the 21:01 Rudolph kernel rerun plus refreshed Ishan and Hillside artifacts: **4 SHA-256-unique complete portfolios**, 0 invalid rows, and **0 strict row updates** against 125,233.
- The rebuilt output stayed byte-identical at 125,233 instructions with SHA-256 `588ad434036f951d687fe01cbecd6fa6b293ce026d104dd902e07c719720d`.
- No duplicate Kaggle submission was made. Evidence: `evals/harvest-20261203-rerun-wave.json`.

## 2026-12-02 — post-125233 dataset negative control

- Audited the refreshed Ishan, Asterios, Goodpjw, Ozertuu, and Mahdi datasets: **143 SHA-256-unique complete portfolios**, 0 invalid candidate rows, and **0 strict row updates** against 125,233.
- The rebuilt output remained byte-identical at 125,233 instructions with SHA-256 `588ad434036f951d687fe01cbecd6fa6b293ce026d104584dd902e07c719720d`.
- No duplicate Kaggle submission was made. Evidence: `evals/harvest-20261203-post-frontier-datasets.json`.

## 2026-12-02 — frontier refresh to 125,233

- The latest Rudolph dataset supplied 12 strict exact-valid reductions: `scored_0139` 169→168, `scored_0172` 149→148, `scored_0269` 259→258, `scored_0527` 198→196, `scored_0582` 158→155, `scored_0688` 150→149, `scored_0724` 155→154, `scored_0764` 184→183, `scored_0817` 153→152, `scored_0839` 161→160, `scored_0861` 148→147, and `scored_0903` 143→142.
- Exact replay passed all 1,000 rows at **125,233 instructions**; output SHA-256 is `588ad434036f951d687fe01cbecd6fa6b293ce026d104584dd902e07c719720d`.
- Kaggle submission **59269105** completed with public score **125,233**, matching exact replay. The CLI leader is `ghostmaxxx` at **123,010**, leaving a verified gap of **2,223**. Top 1 remains unreached.
- Evidence: `evals/frontier-refresh-20261203T1952Z.json` and `evals/harvest-20261203-latest-sources.json`.

## 2026-12-03 — final-wave artifact negative control

- Audited **164 SHA-256-unique complete portfolios** from the refreshed Kaggle workspace against the exact-valid 125,248 frontier.
- Every selected row was valid; there were **0 strict row updates** and **0 invalid candidate rows**.
- The rebuilt output remained byte-identical at 125,248 instructions with SHA-256 `8577ac6f76c14dcc889f4e6d7c90a4b7bda902303719625194801f6c33cb4941`.
- No duplicate Kaggle submission was made. Evidence: `evals/harvest-20261203-final-wave.json`.

## 2026-12-02 - Raunak native LNS negative control

- Extracted Raunak Dey's self-contained C++17 value-DAG LNS from the public notebook and compiled it locally with `g++ -O2 -std=c++17`.
- Probed the 40 longest frontier rows twice (2-3 seconds per row) and the 100 longest rows (8 seconds per row, 8 workers; pair destroy 25%, KMAX=3, DEEPK=1, beam 40).
- All 135 emitted candidate rows were exact-valid; **0 strict improvements**. The probe totals stayed 10,017/10,017 and 27,305/27,305 against the frontier rows.
- Evidence: `evals/raunak-lns-negative-20261202.json` and `work/raunak-validation-20261202.json`. The exact-valid frontier remains **125,259**; no duplicate Kaggle submission was made.

# Experiment log

## 2026-12-03 — post-merge portfolio replay negative control

- Replayed the post-merge Mahdi/Raunak/Prvsiyan pool against the exact-valid 125,231 frontier.
- The parameterized harvest accepted 145 complete SHA-256-unique portfolios; three partial files were skipped by exact-ID filtering, no candidate rows were invalid, and **0 strict row updates** were found.
- The rebuilt output stayed valid and byte-identical at 125,231 (SHA-256 `0a942c9ce2ff8060683276e3bb4816659b05b3a4f9861f9337e9bde1157b7919`).
- Kaggle CLI at 12:01 UTC remained 122,651 for `Smart Santa 🎅`; top 1 remains unreached. No duplicate submission was made.
- Evidence: `evals/harvest-20261204-postmerge-current.json` and `evals/leaderboard-refresh-20261203T1201Z.json`.

The 11:43 UTC Ishan/Raunak refresh independently checked five complete
artifacts and also found zero strict updates; its compact provenance is kept in
`evals/harvest-20261203T1141Z.json`.

## 2026-12-03 — post-125231 harvest and native optimizer negative controls

- Audited 13 SHA-256-unique complete portfolios from the newest Kaggle kernels, including the 11:00 UTC Rudolph run; every row was exact-valid and supplied 0 strict updates over 125,231.
- Ran the native `elfopt` binary on the 250 longest frontier programs at 4 seconds per puzzle with 8 workers; output stayed valid at 125,231 with 0 strict improvements.
- Kaggle CLI at 11:05 UTC showed `Smart Santa 🎅` 122,651 and `ghostmaxxx` 122,652; the verified local gap is 2,580 and top 1 remains unreached.
- Evidence: `evals/harvest-20261203T1112Z.json`, `evals/native-elfopt-20261203T1105Z.json`, and `evals/leaderboard-refresh-20261203T1105Z.json`.

## 2026-12-03 — Alex kernel refresh to 125,231

- Downloaded 12 newly run competition kernels; 8 complete portfolios were unique and exact-audited with 0 invalid candidate rows.
- Alex Chilton’s Rudolph output shortened `scored_0606` from 148 to 147 instructions. The rebuilt 1,000-puzzle frontier is **125,231**, SHA-256 `0a942c9e...7b7919`.
- Kaggle submission **59296190** completed at public score **125,231**, matching exact replay.
- The post-submission Kaggle CLI leader is `Smart Santa 🎅` at **122,654**; the verified gap is **2,577 instructions** and top 1 remains unreached.
- Evidence: `evals/harvest-20261203-kernels-new.json`, `evals/leaderboard-refresh-20261203T0935Z.json`, and `evals/current-baseline.json`.

## 2026-12-03 — 09:10 UTC leaderboard refresh

- Kaggle CLI reports `ghostmaxxx` at **122,933**, `Smart Santa 🎅` at **122,943**, and `wata` at **123,206**.
- The exact-valid local frontier remains **125,232**, leaving a verified gap of **2,299 instructions**. Top 1 remains unreached.
- No new candidate artifact was available and no duplicate submission was made.
- Evidence: `evals/leaderboard-refresh-20261203T0910Z.json`; raw CLI capture is retained under ignored `work/`.


## 2026-12-03 — post-merge leaderboard snapshot

- Kaggle CLI now reports `ghostmaxxx` at **122,977** and `Smart Santa 🎅` at **122,987**.
- The exact-valid local frontier remains **125,233**, leaving a verified gap of **2,256 instructions**. Top 1 remains unreached.
- No new leader artifact was exposed; no duplicate submission was made.

## 2026-12-03 — second public-kernel wave

- Downloaded and exact-audited five additional public kernel outputs from
  Elias, Dennis, Fire_Fir, Subrata, and Jinusun.
- All five portfolios were complete and valid; **0 strict row updates** were
  found against the 125,233 frontier. No duplicate submission was made.
- Evidence: `evals/harvest-20261204-wave2-audit.json`.

## 2026-12-03 — third public-kernel wave

- Audited Mahdi's refreshed public merger and ByteTraveller's 125,233 verified
  frontier.
- Both portfolios were exact-valid and supplied **0 strict row updates**;
  rebuilt output stayed at 125,233.
- Evidence: `evals/harvest-20261204-wave3-audit.json`.

## 2026-12-03 — late Kaggle refresh and optimizer timeout

- Audited the Ishan dataset updated at 23:54 UTC, Avazaku's live-range
  compactor output, and Alex Chilton's completed Rudolph kernel against the
  exact-valid 125,233 frontier.
- Re-audited Ishan's 01:00 UTC dataset refresh; it also tied the frontier.
- The three fresh complete portfolios were exact-valid and supplied **0 strict
  row updates**. Alex's kernel log also reports merged and polished output at
  125,233.
- Asterios `elf_pair` tied the longest practice puzzle at 313 instructions in
  the bounded single-row run; its earlier 20-row run timed out after 600
  seconds before emitting a candidate. No scored result or submission was
  produced.
- Kaggle CLI still reports `ghostmaxxx` at **122,988**. The verified local
  gap is **2,245** instructions; top 1 remains unreached.
- Evidence: `evals/harvest-20261204-ishan-audit.json`,
  `evals/harvest-20261204-ishan-0100-audit.json`,
  `evals/harvest-20261204-avazaku-audit.json`,
  `evals/harvest-20261204-alex-final-audit.json`,
  `evals/harvest-20261204-late-audit.json`, and
  `evals/harvest-20261204-xray-audit.json`.

## 2026-12-02 — excess-0 lineage and live-kernel audit

- Exact-replayed Sefa's `verified-excess0-lineages-pool`: **551/551** lineage rows valid, 551 distinct program contents across 363 puzzles, and **0 strict improvements** over the 125,259 frontier; 163 puzzle rows tied the frontier length.
- Exact-replayed three newly downloaded live kernel submissions: Mahdiseddigh merger 125,259, Georgy fork 125,264, and ByteTraveller verified frontier 125,259. All complete portfolios were valid; none supplied a strict row improvement.
- Evidence: `evals/excess0-live-kernel-audit-20261202.json` and `work/datasets-refresh-20261202/excess0/audit.json`. No portfolio rebuild or Kaggle submission was made.

## 2026-12-02 — frontier refresh to 125,260

- Fresh Sefa HYPERWALK and Goodpjw DAG-LNS datasets supplied one strict exact-valid row improvement: `scored_0205` 120→118.
- The rebuilt portfolio passed exact replay for all 1,000 puzzles at **125,260**; SHA-256 is `3FE6D95205850BA9893F90DA9A70328EFD60B02C7F414F20E1BDA2B368D8329`.
- Kaggle submission **59220344** returned **125,260**, matching local replay. Evidence: `evals/frontier-refresh-20261202T1931Z.json`.

## 2026-12-02 — new-artifact audit at 125,260

- Audited 40 unique CSV artifacts from seven newly downloaded Kaggle datasets; one parse error, zero invalid shorter rows, and zero strict candidates.
- Evidence: `evals/frontier-audit-20261202T1934Z.json`.

## 2026-12-02 — HYPERWALK hotspot negative control

- Ran Sefa HYPERWALK on 25 manifest hotspot puzzles for 20 seconds per row with 8 workers.
- Output remained exact-valid and byte-identical at 125,260; zero strict improvements. Evidence: `evals/hyperwalk-hotspots-negative-20261202.json`.

## 2026-12-02 — HYPERWALK MEGA-LNS 10-row negative control

- Ran the native HYPERWALK scheduler on the 10 longest frontier rows for 20 seconds per row with 8 workers and 59 MEGA-LNS value-set candidates.
- All 1,000 output rows replayed exactly; the output hash stayed `B8DD3179C828687D5A2F64287E830C35C02A19ED553910FCDBAFDF41D82C2C46` at 125,262 instructions.
- Zero strict row improvements were found, so no Kaggle submission was made. Evidence: `evals/hyperwalk-mega-negative-20261202.json`.

## 2026-12-02 — live leaderboard refresh after HYPERWALK probe

- Kaggle CLI reports `ghostmaxxx` at **123,123**, `Smart Manoj` at **123,263**, and `wata` at **123,298**.
- The exact-valid local frontier remains **125,262**, leaving a verified gap of **2,139** instructions. Top 1 is not reached.
- Evidence: `evals/leaderboard-refresh-20261202T1916Z.json`.

## 2026-11-26 — establish a replayable public baseline

- Downloaded the official puzzles, practice puzzles, and sample submission with the Kaggle CLI. The scored set contains 1,000 puzzles; practice contains 200.
- Downloaded public programs and replayed the full portfolios with the local exact referee.
- A stratified 20-puzzle DAG-aware exact cone re-synthesis trial found no instruction savings.
- The retained live-range notebook’s MILP recipe pass reported recipe selections but no instruction savings on its public frontier.
- No Kaggle submission was made.

## 2026-11-26 — refresh the frontier and test value-set search

- Replayed public datasets and notebook outputs, then merged the shortest valid programs.
- A 24-puzzle pilot with triwalk, setwalk, and the slack annealer found no strict savings; details are in evals/value-walk-pilot.json.
- No Kaggle submission was made.

## 2026-11-26 18:24 UTC — refresh and audit the frontier

- Replayed Alex Chilton’s Rudolph output and Asterios’s Apache-2.0 dataset. The two-input shortest-valid merge scored 127,670 across all 1,000 puzzles.
- A wider 86-portfolio audit also scored 127,670, but its complete input manifest was not retained.
- The leaderboard snapshot was 124,413. The local public frontier was 3,257 instructions behind.
- Rudolph ruin-and-recreate, Asterios jointcut, and suffix-rebuild pilots found no strict savings on their tested samples. See the separate eval records.

## 2026-11-26 18:55 UTC — verify a public program improvement

- Asterios’s Apache-2.0 notebook exposed a 104-instruction replacement for scored_0456, attributed to goodpjw2008’s Apache-2.0 triwalk optimizer.
- The patch reduced the then-current merge from 127,664 to 127,663. This historical patch is no longer needed for the current frontier.
- The 79-file audit replayed to 127,664 before that patch. Its manifest was later expanded and superseded by the newer audit.

## 2026-11-26 19:51 UTC — audit the refreshed public pool

- The exact 93-input audit replayed to 127,646 across all 1,000 puzzles, with output SHA-256 128576524934F45650D78F2828A9466E28982CCF0D62A35398CE680F39F8D9F2.
- The scored puzzle file hash remained unchanged.
- The leaderboard snapshot was 124,386. No Kaggle submission was made.

## 2026-11-26 20:11 UTC — update to the latest verified frontier

- Refreshed Kaggle’s public kernels and datasets, then replayed the new candidates. The latest Ozertuu output and its dataset copy both score 127,644; the refreshed Asterios, Alex Chilton, and Viktor Barbarich files score 127,645, and Ishan Karnick’s file scores 127,647.
- The refreshed audit kept the original 93 paths and added seven distinct file contents. The 100 path entries contained 77 unique hashes and 23 byte-identical copies.
- The merge across those 100 path entries was valid at 127,644 instructions. Selected source counts and input hashes were recorded in evals/public-audit-inputs.json. Output SHA-256: 22007EEF6A4ACCE4155C68A0842CFA02B2292E808B7819B19BE9197B636CB35B.
- Kaggle’s leaderboard was checked at 20:05 UTC: 124,386. The verified local gap is 3,258 instructions. No Kaggle submission was made.

## 2026-11-26 20:19 UTC — replay the newest Ishan portfolio

- Ishan Karnick’s dataset updated at 20:12 UTC and its notebook ran at 20:13 UTC. The dataset and kernel output are byte-identical; both validate at 127,645 instructions.
- Added that unique file to the 101-path audit. The paths contain 78 unique file hashes and 23 duplicate copies. Rebuilding from 78 unique files remains valid at 127,644 with the same output hash, so the new portfolio adds no shorter rows.
- Kaggle’s leaderboard check at 20:19 UTC still shows 124,386 at the top, leaving a 3,258-instruction gap. No Kaggle submission was made.

## 2026-11-26 20:25 UTC — refresh the leaderboard

- The public candidate list is unchanged; the best verified local portfolio remains 127,644.
- Kaggle’s leaderboard now shows 124,367, submitted at 20:24:51 UTC. The local gap is 3,277 instructions. No Kaggle submission was made.

## 2026-11-27 10:17 UTC — replay the latest public frontier

- Downloaded the newest public notebook outputs for Ozertuu, Ishan Karnick, Goodpjw, Viktor Barbarich, Elias Shieh, Alex Chilton, Evgen Dvorkin, ByteTraveller, RoyalAceCat, and AADIGUPTA.
- All 10 candidate CSVs replayed successfully across 1,000 puzzles. Their individual totals range from 127,341 to 127,361; one Ishan file is byte-identical to a Goodpjw file, and a non-submission analysis CSV was excluded.
- The exact merge of 86 unique candidates scored 127,341 with zero invalid programs. This is 303 instructions below the previous local frontier. Output SHA-256: A1BCCD0D2D79AEFEFB30E57DE42385587FB4115506C17E27EB38D815B0FC9337.
- The candidate manifest now records source links and available run/retrieval metadata. Legacy artifact versions that were not captured are marked as unavailable rather than inferred.
- Kaggle’s leading public score was 124,099 at 10:29 UTC, leaving a 3,242-instruction gap. No Kaggle submission was made.

## 2026-11-27 10:43 UTC — update the public frontier to 127,335

- Replayed Ozertuu’s 10:40:19 UTC kernel output. It is valid across all 1,000 puzzles at 127,335 instructions.
- Merging it with the audited pool reduced the verified total from 127,340 to 127,335. The manifest now pins 91 unique inputs from 116 candidate paths; 25 byte-identical paths are recorded separately.
- Rebuilt from the manifest after verifying every input and puzzle hash. Output SHA-256: 76C9BBE0D5BF3C9A631D83094398514A64BD5709F67A6BC2813406E1BECA7C2F.
- A newer Goodpjw run reported 127,338 in its title, but its downloaded output contained no submission-shaped CSV and was not replayed.
- Kaggle’s leading public score was 124,099 at 10:42 UTC, leaving a 3,236-instruction gap. No Kaggle submission was made.

## 2026-11-27 10:50 UTC — update the public frontier to 127,334

- Replayed Viktor Barbarich’s 10:45:20 UTC kernel output. It is valid across all 1,000 puzzles at 127,334 instructions.
- Adding the output to the audited pool reduced the verified total by one instruction. The manifest now pins 92 unique inputs from 117 candidate paths; 25 duplicate paths remain provenance-only.
- Rebuilt from the manifest after checking the puzzle and every candidate SHA-256. Output SHA-256: E5D330E45C0B9AD355C25CBEFE09C916F385EBFC0A535C096EC2F8B7F6F08120.
- Kaggle’s leading public score was 124,099 at 10:49 UTC, leaving a 3,235-instruction gap. No Kaggle submission was made.

## 2026-11-27 10:56 UTC — refresh the leaderboard and public runs

- The leaderboard still shows 124,099 at the top; the verified local frontier remains 127,334, a 3,235-instruction gap.
- Goodpjw’s newest kernel title reports 127,333, but Kaggle’s output endpoint returned no CSV. It was not replayed or added to the verified pool.

## 2026-11-27 11:23 UTC — refresh the public frontier to 127,329

- Refreshed Alex Chilton, Ozertuu, Goodpjw, Ishan Karnick, and Viktor Barbarich datasets and kernel outputs. Every distinct candidate file replayed validly across all 1,000 scored puzzles. The newest Ozertuu and Goodpjw portfolios each replay at 127,330; merging Ozertuu with the 127,333 local frontier saves three instructions on scored_0230, scored_0456, and scored_0509.
- Elias Shieh and Viktor Barbarich each published another 127,330 output; neither shortened the merged portfolio. ELDLABL0’s structural-analysis output also replays at 127,330 and shortens scored_0031 from 237 to 236 instructions.
- The final public-input merge is 127,329 instructions with zero invalid programs. It improves the 127,334 checkpoint by five instructions. Output SHA-256: 5167FAFCE4AF9B7B60CD5AE76CE1F75A408304BC6019663829AED413C3DAFBD8.
- The manifest now records 104 unique candidate inputs from 136 candidate paths; 32 byte-identical paths are provenance-only. Puzzle and input SHA-256 values are pinned in evals/public-audit-inputs.json.
- The Deterministic Atlas Solver output replayed at 131,946 on scored puzzles and 32,650 on practice; its merge added no savings. Other fresh candidates that tied or scored higher than the current frontier were retained in the audit manifest.
- Kaggle’s leading visible score remained 124,099 at 11:23 UTC, leaving a 3,230-instruction gap. No Kaggle submission was made.

## 2026-11-27 11:47 UTC — verify the latest public candidate

- Replayed Viktor Barbarich’s 11:38 UTC output: 127,329 instructions across 1,000 puzzles, zero invalid programs; SHA-256 `48AE9CDBA49644E6398DCA65ED585D6CA26C116ED233FDC3BA11D9C28ABC2062`.
- Rebuilt with 105 unique inputs from 137 candidate paths, omitting 32 byte-identical paths. The verified portfolio stayed at 127,329 with the same output SHA-256, `5167FAFCE4AF9B7B60CD5AE76CE1F75A408304BC6019663829AED413C3DAFBD8`; the new candidate supplied no selected rows.
- Kaggle CLI public leaderboard check at 11:47 UTC: 124,099, leaving a 3,230-instruction gap. No submission was made. The updated audit is in `evals/public-audit-inputs.json`; the checkpoint is in `evals/frontier-refresh-2026-11-27T1147Z.json`.

## 2026-11-27 12:11 UTC — merge the newest public optimizer outputs

- Refreshed recent ELDLABL0, Goodpjw, Ishan Karnick, and Viktor Barbarich kernel outputs. All downloaded CSVs replay validly across 1,000 puzzles; the Goodpjw and ELDLABL0 outputs are byte-identical at 127,328.
- Added three distinct files to the pinned audit. The 108-input merge across 143 candidate paths (35 duplicates) scores 127,328 with zero invalid programs; output SHA-256 `72FDB07A176DDF46D80B52B5D6A518CA87462B32C722D0888950169FD1435A8F`. It saves one instruction on `scored_0463` (96 to 95).
- Kaggle CLI public leaderboard check at 12:11 UTC: 124,099, leaving a 3,229-instruction gap. No submission was made. Full candidate and score details are in `evals/public-audit-inputs.json` and `evals/frontier-refresh-2026-11-27T1211Z.json`.

## 2026-11-27 13:19 UTC — verify the 127,322 public frontier

- Refreshed 12:57 UTC candidate outputs, the latest OpPrime output, and Goodpjw’s 13:14 UTC run. The seven unique new files replayed validly; Goodpjw’s latest file scores 127,322, and its two output paths are byte-identical.
- Rebuilt the portfolio from 122 unique files across 167 candidate paths (45 duplicate paths). The valid merge scores 127,322 across all 1,000 puzzles and shortens `scored_0144` from 105 to 104 instructions. Output SHA-256: `D458A4E3FC322C8CFF95ABD30A7B94E41AC4D606EE3372B18CD238D55AAE2B9D`.
- Kaggle’s public leaderboard check at 13:19 UTC remained 124,099, leaving a 3,223-instruction gap. No submission was made. The audit and replay details are in `evals/public-audit-inputs.json` and `evals/frontier-refresh-2026-11-27T1319Z.json`.

## 2026-11-27 13:27 UTC — compare two practice-first optimizer pilots

- Deterministic target-branch pruning reduced the 200-puzzle practice portfolio from 32,650 to 32,649 by shortening `practice_0098` from four instructions to three. Applying it to the current scored frontier saved nothing; the result remained valid at 127,322.
- A temporary fix for missing operand producers allowed the public CP-SAT recombination notebook to run on the five longest practice programs. It returned no scheduleable candidate on those puzzles; OR-Tools remained isolated with `uvx` and no project dependency was added.
- Separate input hashes, puzzle IDs, timing, and results are recorded in `evals/target-branch-prune-practice-pilot-2026-11-27T1327Z.json` and `evals/cpsat-practice-pilot-2026-11-27T1327Z.json`.

## 2026-11-27 14:55 UTC — refresh public frontier to 127,316

- Replayed 25 candidate paths from the 14:24–14:55 Kaggle refreshes; 17 file contents were new after hash deduplication. The refreshed pool has 139 unique inputs across 192 paths, with 53 duplicate paths recorded separately.
- The valid merge scores 127,316 over all 1,000 puzzles, three instructions below the 127,319 checkpoint. Goodpjw's 127,316 output supplies the changes on scored_0334, scored_0588, and scored_0591; output SHA-256: 34E2FC2B4F5510EC1E999BA8BF53F065A4298EE5960853B90B16817E187EC026.
- Kaggle CLI leaderboard check at 14:55 UTC: 124,053, leaving a 3,263-instruction local gap. No submission was made.
- Goodpjw's 14:51 kernel output and 14:49 dataset snapshot agree byte-for-byte at 127,316. The 127,317 Viktor/ELDLABL0 candidates and Ishan's 127,318 candidate were also replayed and did not shorten the merge.
- Alex Chilton's 14:32 kernel output request returned no downloadable CSV. Its retrieved 127,320 candidate remains in the replay audit.
- Removed 105 ignored scratch files from data/processed; kept the current frontier and the historical artifacts referenced by evaluation records.

## 2026-11-27 15:27 UTC — test target-block rebuilding on practice

- Compiled Atakan Aldemir's Apache-2.0 `elf_block_rebuild` source from the Goodpjw dataset and ran it for one second each on the 20 practice puzzles with the largest measured headroom. Every returned program replayed; none was strictly shorter than the 32,649-instruction practice baseline.
- The source hashes, parameters, sample IDs, input hash, and runtime are in `evals/block-rebuild-practice-pilot-2026-11-27T1520Z.json`. The trial output matched the baseline byte-for-byte and was discarded.

## 2026-11-27 15:21 UTC — test shared synthesis on practice

- Ran the Apache-2.0 from-scratch shared-synthesis stage on the three practice puzzles with the largest measured headroom. It generated longer programs and no strict savings; the 32,649-instruction practice portfolio stayed unchanged.
- Parameters, source hashes, generated lengths, and replay result are in `evals/shared-synthesis-practice-pilot-2026-11-27T1530Z.json`. The duplicate output was discarded.

## 2026-11-27 15:37 UTC — refresh the public frontier to 127,310

- Downloaded and replayed the latest Goodpjw, Ishan, and Viktor outputs. Goodpjw and Ishan's 127,310 portfolios are byte-identical; Goodpjw's distinct live-merge output and Viktor's 127,311 output also validate.
- The 142-input merge across 196 paths (54 duplicates) scores **127,310** and saves six instructions on four puzzles. Output SHA-256: `E21517675DC5A287B7C61875071FA37FB5907C44E01EF966CC9C0716CD2A29DA`.
- Kaggle's top public score was 124,053 at 15:37 UTC, leaving a 3,257-instruction gap. No Kaggle submission was made. Full hashes and replay results are recorded in `evals/public-audit-inputs.json` and `evals/frontier-refresh-2026-11-27T1530Z.json`.

## 2026-11-27 16:09 UTC — refresh the public frontier to 127,294

- Downloaded and replayed the latest Goodpjw 127,296, Ishan 127,296, and Ozertuu 127,296 outputs. Ishan’s file is byte-identical to Goodpjw’s live-merge artifact. Sargis Khachatryan’s live-range compactor output replays at 127,295; Goodpjw’s later output replays at 127,294. Alex Chilton’s newest kernel returned no downloadable output.
- The 148-file pool across 203 candidate paths (55 byte-identical paths) replays validly at 127,294, saving 16 instructions from the previous 127,310 frontier. Output SHA-256: 80723BC1FE97BF3B3E817D221B72CC86A752F59A0CD0DE9916F62DF10710A2CB.
- Kaggle’s top public score remained 124,053 at 16:09 UTC, leaving a 3,241-instruction gap. No submission was made. The complete hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1602Z.json.

## 2026-11-27 16:28 UTC — refresh the public frontier to 127,290

- Downloaded and replayed the latest Ozertuu 127,290, Goodpjw 127,292, Ishan 127,293, and ELDLABL0 127,293 outputs. Every CSV was valid across all 1,000 puzzles.
- The 153-file pool across 208 candidate paths (55 duplicate paths) replays validly at 127,290, saving four instructions from the previous 127,294 frontier. Output SHA-256: EF6F455AADE01231A5FCE899C4D56CCBC09246733781396F0EC61806A279CF50.
- Kaggle’s top public score remained 124,053 at 16:28 UTC, leaving a 3,237-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1621Z.json.

## 2026-11-27 17:11 UTC — refresh the public frontier to 127,267

- Downloaded and replayed the latest Goodpjw 127,267, Ozertuu 127,268, Ishan 127,269, Elias 127,280, and ELDLABL0 127,288 outputs. Every CSV was valid across all 1,000 puzzles.
- The 159-file pool across 214 candidate paths (55 duplicate paths) replays validly at 127,267, saving 23 instructions from the previous 127,290 frontier. Output SHA-256: A0D847A789DC66F34CC570DF0CFA3119D7199AA9A054D443C7B37F3FD0D4F2C3.
- Kaggle's top public score was 124,010 at 17:11 UTC, leaving a 3,257-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1710Z.json.

## 2026-11-27 17:30 UTC — refresh the public frontier to 127,265

- Replayed Goodpjw’s 127,265 Triwalk output and its live-merge artifact. Both are valid across all 1,000 puzzles and byte-identical.
- The 160-file pool across 216 candidate paths (56 duplicate paths) replays validly at 127,265, saving two instructions from the previous 127,267 frontier. Output SHA-256: 7806F37C9EC4563A59FB6312CBC0E7E6BCE872B42DD1220233D81CEB53104D80.
- Kaggle’s top public score remained 124,010 at 17:30 UTC, leaving a 3,255-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1725Z.json.

## 2026-11-27 18:07 UTC — refresh the public frontier to 127,263

- Replayed Goodpjw’s 127,263, Viktor’s 127,263, and ELDLABL0’s 127,264 outputs. All are valid across all 1,000 puzzles; the Goodpjw live-merge and Viktor animated outputs are byte-identical to their paired candidates.
- The 163-file pool across 221 candidate paths (58 duplicate paths) replays validly at 127,263, saving two instructions from the previous 127,265 frontier. Output SHA-256: 231D72BA7E6CE7E8CE6579C6B3E6C8811019664DEB2EBE87858D40F2AFA695AC.
- Kaggle’s top public score remained 124,010 at 18:07 UTC, leaving a 3,253-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1800Z.json.

## 2026-11-27 18:21 UTC — refresh the public frontier to 127,240

- Replayed Goodpjw 127,240, Ishan 127,240, ELDLABL0 127,240, and Elias 127,250 outputs. Every CSV was valid across all 1,000 puzzles; Goodpjw’s live-merge artifact is byte-identical to ELDLABL0’s output.
- The 167-file pool across 226 candidate paths (59 duplicate paths) replays validly at 127,240, saving 23 instructions from the previous 127,263 frontier. Output SHA-256: 5B3FCDC9A0E799A51F16329FAF466F7EB94D047004AE98EA6C813CA437268463.
- Kaggle’s top public score remained 124,010 at 18:21 UTC, leaving a 3,230-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1820Z.json.

## 2026-11-27 19:18 UTC - refresh the public frontier to 127,209

- Replayed Goodpjw, Ishan, and Ozertuu 127,209 outputs plus Elias 127,222. Every CSV was valid across all 1,000 puzzles; Goodpjw and Ozertuu are byte-identical, while the live-merge artifact is distinct.
- The 171-file pool across 231 candidate paths (60 duplicate paths) replays validly at 127,209, saving 31 instructions from the previous 127,240 frontier. Output SHA-256: 000C751A82FDDB7577A5B0BFC3C0511974C6F2CED315596971E369C28BBCD7E5.
- Kaggle's top public score remained 124,010 at 19:18 UTC, leaving a 3,199-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1915Z.json.

## 2026-11-27 19:57 UTC - refresh the public frontier to 127,204

- Replayed Ishan 127,206, Ozertuu 127,204, Goodpjw 127,207, Rishabh 127,213, ELDLABL0 127,208, and Alex 127,207 outputs. Every CSV was valid across all 1,000 puzzles; Goodpjw's two files are byte-identical.
- The 177-file pool across 238 candidate paths (61 duplicate paths) replays validly at 127,204, saving 5 instructions from the previous 127,209 frontier. Output SHA-256: 089E0048700D50ECC15FB87BD1EDB2F590DD079ED3283D604A65963FACBE07FB.
- Kaggle's top public score remained 124,010 at 19:57 UTC, leaving a 3,194-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T1948Z.json.

## 2026-11-27 20:11 UTC - refresh the public frontier to 127,199

- Replayed Ozertuu 127,199, Ishan 127,202, Goodpjw 127,202, and Vignesh 127,202 outputs. Every CSV was valid across all 1,000 puzzles.
- The 182-file pool across 243 candidate paths (61 duplicate paths) replays validly at 127,199, saving 5 instructions from the previous 127,204 frontier. Output SHA-256: 5C38E2DB297262E40DAE69C5B2E4B550B69E9EDF9235751E38F1EB054437F680.
- Kaggle's top public score was 123,989 at 20:11 UTC, leaving a 3,210-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T2008Z.json.

## 2026-11-27 20:36 UTC - refresh the public frontier to 127,192

- Replayed Ozertuu 127,192, Ishan 127,198, and Goodpjw 127,193 outputs. Every CSV was valid across all 1,000 puzzles; the Goodpjw outputs were both valid.
- The 186-file pool across 247 candidate paths (61 duplicate paths) replays validly at 127,192, saving 7 instructions from the previous 127,199 frontier. Output SHA-256: B7E450848FC81CD0E8E56846258BAEE3FD2EB13D5FAC8337DA3F581102AE8DEF.
- Kaggle's top public score remained 123,989 at 20:36 UTC, leaving a 3,203-instruction gap. No submission was made. Full hashes and row-level replay are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T2034Z.json.


## 2026-11-27 21:09 UTC - refresh the public frontier to 127,189

- Replayed the newest Ozertuu, Ishan, and Goodpjw 127,189 outputs plus ELDLABL0 127,191 and the Lucifer X-Ray artifacts. All complete candidates were valid across all 1,000 puzzles; two duplicate byte paths and two incomplete X-Ray helper files were recorded separately.
- The 195-file pool across 258 candidate paths (63 duplicate paths) replays validly at 127,189, saving 3 instructions from the previous 127,192 frontier on scored_0341 (113 to 112), scored_0533 (105 to 104), and scored_0696 (73 to 72). Output SHA-256: 26E9E0C715DC39DE0F5CC84B2EA5CDACC2F882F241D0F7C80709ED5E9B47491B.
- Kaggle's top public score was 123,983 at 21:09 UTC, leaving a 3,206-instruction gap. No submission was made. Full hashes and replay details are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T2109Z.json.


## 2026-11-27 21:52 UTC - refresh the public frontier to 127,181

- Replayed Ozertuu and Goodpjw 127,181 outputs, Ishan 127,184, Avazaku 127,183, ELDLABL0 127,186, and Hillside 127,187. All seven complete outputs were valid across all 1,000 puzzles; Ozertuu and Goodpjw's regular output is byte-identical, while Goodpjw's live-merge output is distinct.
- The 201-file pool across 265 candidate paths (64 duplicate paths) replays validly at 127,181, saving 8 instructions from the previous 127,189 frontier on scored_0290 (137 to 135), scored_0543 (90 to 89), scored_0691 (123 to 122), scored_0710 (103 to 102), scored_0743 (95 to 94), scored_0753 (85 to 84), and scored_0775 (112 to 111). Output SHA-256: 0FF3A1721ABD3FFADEEE9613798022C4956C36BD027B32236811BBBC25B82B7C.
- Kaggle's top public score was 123,978 at 21:52 UTC, leaving a 3,203-instruction gap. No submission was made. Full hashes and replay details are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T2152Z.json.


## 2026-11-27 22:10 UTC - refresh the public frontier to 127,176

- Replayed Goodpjw 127,176 outputs, Ishan 127,178, ELDLABL0 127,180, and Avazaku 127,181. All five complete outputs were valid across all 1,000 puzzles; Goodpjw's regular and live-merge artifacts are distinct.
- The 206-file pool across 270 candidate paths (64 duplicate paths) replays validly at 127,176, saving 5 instructions from the previous 127,181 frontier on scored_0319 (205 to 204), scored_0704 (108 to 107), scored_0710 (102 to 101), scored_0772 (107 to 106), and scored_0801 (92 to 91). Output SHA-256: 44B7C29FF80354BE956ACAD9948403E2CC804BAE547177F8AC5636CD4865EC53.
- Kaggle's top public score was 123,974 at 22:10 UTC, leaving a 3,202-instruction gap. No submission was made. Full hashes and replay details are in evals/public-audit-inputs.json and evals/frontier-refresh-2026-11-27T2210Z.json.
## 2026-11-27 22:35 UTC — refresh the public frontier to 127,171

- Replayed Ozertuu’s newest verified-frontier output from the 22:30 UTC kernel run. It validates across all 1,000 scored puzzles at 127,171 instructions; Asterios’s paired analysis reports the same strict change on `scored_0898` (77 to 76) but did not emit a submission CSV.
- The 212-file pool across 277 candidate paths (65 byte-identical paths) replays validly at 127,171, saving one instruction from the 127,172 checkpoint. Output SHA-256: `0069DFA99116EA1CEA48881F87954E40D8D57EF00EDC8B39AB46FC1609D5AA29`.
- Kaggle’s top public score was 123,964 at 22:35 UTC, leaving a 3,207-instruction gap. No Kaggle submission was made. Full hashes and replay details are in `evals/public-audit-inputs.json` and `evals/frontier-refresh-2026-11-27T2235Z.json`.
## 2026-11-27 22:53 UTC — refresh the public frontier to 127,167

- Replayed six new public outputs from Ozertuu, Goodpjw, Ishan, ELDLABL0, and Hanif. All are valid across the 1,000 scored puzzles; ELDLABL0 supplies three strict improvements and Ozertuu supplies one.
- The 218-file pool across 283 candidate paths (65 byte-identical paths) replays validly at 127,167, saving four instructions from the 127,171 checkpoint on `scored_0153` (93 to 91), `scored_0297` (112 to 111), and `scored_0319` (203 to 202). Output SHA-256: `49D544996EFC1A55066FE7B3E5FC1259200DB04103B00AC168A22E8C3111D54A`.
- Kaggle’s top public score was 123,955 at 22:53 UTC, leaving a 3,212-instruction gap. No Kaggle submission was made. Full hashes and replay details are in `evals/public-audit-inputs.json` and `evals/frontier-refresh-2026-11-27T2245Z.json`.

## 2026-11-28 14:35 UTC — submit the 127,159 frontier

- Merged the 23:45Z and 23:55Z public refreshes into 230 unique inputs. The exact replay was valid at 127,159 instructions; output SHA-256 was `58C229B7D1A132675CDC76B1C30147DA801790AD9F8E119C1FD06A09796CD2B4`.
- Submitted `frontier-plus-2355Z-all.csv` as Kaggle submission `59056872`; Kaggle returned public score 127,159.

## 2026-11-28 17:13 UTC — refresh and submit the 126,819 frontier

- Pulled the newest public kernels and nine complete dataset portfolios. Every complete candidate replayed validly across all 1,000 scored puzzles.
- The merged pool reached 126,825 from the kernel batch, then 126,819 after adding the latest dataset files. Six rows improved: `scored_0114`, `scored_0593`, `scored_0813`, `scored_0844`, `scored_0907`, and `scored_0967`.
- Final output SHA-256: `E14CF247594BF156347275BBE96394C128CC05223AC16283B9E32FE3296B9669`. The manifest now has 256 unique inputs across 326 candidate paths and 70 duplicate paths.
- Submitted `frontier-plus-2026-11-28T1713Z-datasets.csv` as Kaggle submission `59064547`; Kaggle returned public score 126,819. The leaderboard snapshot was 123,648, leaving a 3,171-instruction gap.
- Compiled Goodpjw's `elfopt.cpp` and `triwalk.cpp`. The Windows-safe native runner tested the 250 longest programs for 8–10 seconds each with no strict improvement; both runs remained valid at 127,159 before the newer public refresh.


## 2026-11-28 19:22 UTC — refresh and submit the 126,816 frontier

- Replayed 20 complete portfolio paths from the 19:13 UTC Kaggle refresh. Ten were byte-new after SHA-256 deduplication; all complete portfolios were valid across all 1,000 scored puzzles.
- The merged pool moved from 126,819 to **126,816** instructions. `scored_0329` shortened from 113 to 111 and `scored_0967` from 97 to 96. The manifest now records 266 unique files across 346 candidate paths and 80 duplicate paths.
- Output SHA-256: `C2DD694CFBC96A4A66E05DA485DCFF28CA6F1949579D7EA232AA7DA85ABC0C92`.
- Submitted `frontier-plus-2026-11-28T1913Z.csv` as Kaggle submission `59066772`; Kaggle returned public score 126,816. The leaderboard snapshot remained 123,648, leaving a 3,168-instruction gap. Top 1 was not reached.
- The next target is new intermediate-value search on the remaining highest-headroom puzzles; the tested native runs remain negative controls.


## 2026-11-29 16:37 UTC — refresh and submit the 126,616 frontier

- Replayed 17 complete portfolio paths from the 15:54 UTC Kaggle refresh. Ten were byte-new after SHA-256 deduplication; every complete portfolio was valid across all 1,000 scored puzzles.
- The merged pool moved from 126,816 to **126,616** instructions, saving 200 across 111 puzzles. The Alex portfolio supplied 109 selected rows and Goodpjw supplied two.
- The manifest now records 276 unique files across 363 candidate paths and 87 duplicate paths. Output SHA-256: `248E5BD5C42E3E7E23CB7DBA71F584F102726199E48FAD2DFFE5E8093976AC26`.
- Submitted `frontier-plus-2026-11-29T1554Z.csv` as Kaggle submission `59112767`; Kaggle returned public score 126,616. The leaderboard snapshot remained 123,648, leaving a 2,968-instruction gap. Top 1 was not reached.
- Continue with new intermediate-value and target-order search on the remaining headroom; public portfolio harvesting remains useful for strict row complements.

## 2026-11-29 17:41 UTC — refresh and submit the 126,601 frontier

- Replayed 55 complete candidate paths from the 17:12, 17:34, and 17:41 UTC retrieval waves. Thirty-four were byte-new after SHA-256 deduplication; every complete candidate was valid across all 1,000 puzzles.
- The merged pool moved from 126,616 to **126,601** instructions, saving 15 across nine puzzles. The selected changes include `scored_0804` (105→101), `scored_0833` (108→105), `scored_0020` (235→233), `scored_0896` (129→128), and `scored_0703` (161→160).
- The manifest now records 310 unique files across 418 candidate paths (108 duplicate paths). Output SHA-256: `5AB9450EADD4B1AC84C3A77F5EF0CAA6324BA5CC4E567FFA64D2D2C0FA797BDF`.
- Submitted `frontier-plus-2026-11-29T1741Z.csv` as Kaggle submission `59116559`; Kaggle returned public score 126,601. The public leader remained 123,648, leaving a 2,953-instruction gap. Top 1 was not reached.
- `elfopt.exe` and `triwalk.exe` each searched the 100 longest programs for 12 seconds per puzzle. Both returned zero strict improvements and replayed validly at 126,601.

## 2026-11-29 18:53 UTC — refresh and submit the 126,597 frontier

- Downloaded the latest public versions of the Alex Chilton, Asterios Panoras, Goodpjw, Ishan Karnick, Ozertuu, Yusuke Togashi, and Hillside Collective datasets. Seven complete files were byte-new; four additional candidate paths were byte-identical duplicates.
- The merged pool moved from 126,601 to **126,597** instructions, saving 4 across three puzzles. Goodpjw supplied `scored_0574` (95→93); Alex supplied `scored_0804` (101→100) and `scored_0888` (112→111).
- The exact manifest replay used 317 unique files across 429 candidate paths, with 112 duplicate paths omitted from build inputs. Output SHA-256: `C62C4093FA5EC0431F83E580422AB379554E6F6C3E00D74B0F7D2C9295CD5AC9`.
- Submitted `frontier-plus-2026-11-30Tcurrent.csv` as Kaggle submission `59118139`; Kaggle returned public score 126,597. The public leaderboard check at 18:53 UTC was 123,500, leaving a 3,097-instruction gap. Top 1 was not reached.


## 2026-11-29 20:34 UTC — refresh and submit the 126,593 frontier

- Rebuilt the corrected 318-file pool across 430 candidate paths; all 1,000 selected programs passed exact replay. The merge improved the 126,597 frontier by 4 instructions on `scored_0783` (102→100) and `scored_0812` (94→92).
- Output SHA-256: `75338B9F9B35BA62734CC165F010868736D0A9456B25ED7DD1E39CE8E746AD06`.
- Submitted `frontier-plus-2026-11-30Tcurrent.csv` as Kaggle submission `59121492`; Kaggle returned public score 126,593. The public leader remained 123,500, leaving a 3,093-instruction gap. Top 1 was not reached.
- The added OpPrime artifact is pinned in `evals/public-audit-inputs.json`; the full replay record is `evals/frontier-refresh-2026-11-29T2034Z.json`.


## 2026-11-29 21:11 UTC — refresh and submit the 126,586 frontier

- Harvested the newest Ozertuu, Goodpjw, Hillside, Alex, Asterios, Ishan, and Yusuke public artifacts. Ten were byte-new after SHA-256 deduplication; six additional candidate paths were byte-identical duplicates. Every complete candidate was valid across all 1,000 puzzles.
- The merged pool moved from 126,593 to **126,586** instructions, saving 7 across five puzzles: `scored_0588` (131→130), `scored_0734` (135→134), `scored_0825` (110→108), `scored_0835` (100→98), and `scored_0896` (128→127).
- The manifest now records 328 unique files across 446 candidate paths (118 duplicate paths). Output SHA-256: `8A01019478C691E635202DA603B460B2EE3587A5470E01BF3732EE357BC576D5`.
- Submitted `frontier-plus-2026-11-30Tcurrent.csv` as Kaggle submission `59122830`; Kaggle returned public score 126,586. The public leader remained 123,500, leaving a 3,086-instruction gap. Top 1 was not reached.
- The full replay record is `evals/frontier-refresh-2026-11-29T2112Z.json`; raw inputs remain outside Git.


## 2026-11-29 21:53 UTC — refresh and submit the 126,583 frontier

- Replayed 17 candidate paths from the 21:34 UTC Kaggle refresh. Ten were SHA-256-unique complete files and seven were byte-identical duplicates; every complete candidate was valid across all 1,000 scored puzzles.
- The merged pool moved from 126,586 to **126,583** instructions, saving 3 across `scored_0588` (130→129) and `scored_0885` (152→150).
- The manifest now records 338 unique files across 463 candidate paths (125 duplicate paths). Output SHA-256: `B4FB34857800BED34D2F2952962C08BE383D21E4F0E51CEF99DCE6AE6C835F55`.
- Submitted `frontier-plus-2026-11-30Tcurrent.csv` as Kaggle submission `59123856`; Kaggle returned public score 126,583. The public leader remained 123,500, leaving a 3,083-instruction gap. Top 1 was not reached.
- Full replay provenance is in `evals/frontier-refresh-2026-11-29T2153Z.json`; raw inputs and generated portfolios remain outside Git.


## 2026-11-29 22:22 UTC — refresh and submit the 126,581 frontier

- Replayed 12 candidate paths from the 22:12 UTC Kaggle refresh. Eight were SHA-256-unique complete files and four were byte-identical duplicates; every complete candidate was valid across all 1,000 scored puzzles.
- The merged pool moved from 126,583 to **126,581** instructions, saving 2 across `scored_0462` (106→105) and `scored_0588` (129→128).
- The manifest now records 346 unique files across 475 candidate paths (129 duplicate paths). Output SHA-256: `6A7F65B375784C2E8B821245C52A7B9C730A6543ECAECD2B04FFB77FB60762FB`.
- Submitted `frontier-plus-2026-11-29T2212Z.csv` as Kaggle submission `59125044`; Kaggle returned public score 126,581. The public leader remained 123,500, leaving a 3,081-instruction gap. Top 1 was not reached.
- Full replay provenance is in `evals/frontier-refresh-2026-11-29T2222Z.json`; raw inputs and generated portfolios remain outside Git.

## 2026-11-29 22:45 UTC — refresh and submit the 126,579 frontier

- Downloaded the latest public versions of the Alex, Asterios, Goodpjw, Hillside, Ishan, Ozertuu, Georgy, and Yusuke datasets. Eight candidate files were SHA-256-unique and one was a byte-identical duplicate; every complete candidate passed exact replay.
- The merged pool moved from 126,581 to **126,579** instructions, saving 2 on `scored_0588` (128→126). The 126-instruction program is independently present in the latest Alex, Asterios, Goodpjw, Hillside, Ishan, and Ozertuu artifacts.
- The manifest now records 354 unique files across 484 candidate paths (130 duplicate paths). Output SHA-256: `18065B4AB6E862DA714A746245FF9F95FBF88761F51F2487DF53103F4BB9FD9F`.
- Submitted `frontier-plus-2026-11-29T2245Z.csv` as Kaggle submission `59125883`; Kaggle returned public score 126,579. The public leader remained 123,500, leaving a 3,079-instruction gap. Top 1 was not reached.
- Full replay provenance is in `evals/frontier-refresh-2026-11-29T2250Z.json`; raw inputs and generated portfolios remain outside Git.

## 2026-11-29 23:07 UTC — refresh and submit the 126,576 frontier

- Downloaded the newest public versions of the Asterios, Goodpjw, Ishan, Ozertuu, and Alex datasets. Five candidate files were SHA-256-unique and four were byte-identical duplicates; every complete candidate passed exact replay.
- The merged pool moved from 126,579 to **126,576** instructions, saving 3 on `scored_0226` (110→107). The 107-instruction program is independently present in the latest Asterios, Goodpjw, Ishan, and Ozertuu artifacts.
- The manifest now records 359 unique files across 493 candidate paths (134 duplicate paths). Output SHA-256: `85629EB1B5DD1182B06C536DDC304AF38BA69E369D2329D2C3FC1CCAB06ABE3D`.
- Submitted `frontier-plus-2026-11-29T2307Z.csv` as Kaggle submission `59126621`; Kaggle returned public score 126,576. The public leader remained 123,500, leaving a 3,076-instruction gap. Top 1 was not reached.
- Full replay provenance is in `evals/frontier-refresh-2026-11-29T2313Z.json`; raw inputs and generated portfolios remain outside Git.

## 2026-11-29 23:48 UTC — refresh and submit the 126,572 frontier

- Harvested the newest Goodpjw Triwalk, Ozertuu verified-frontier, and Yusuke hourly-frontier kernel outputs. Four complete files were byte-new; all replayed validly across 1,000 puzzles.
- The exact merge moved from 126,576 to **126,572** instructions, saving four on `scored_0379` (106→104) and `scored_0936` (139→137). The output hash is `F564DE5E65B9360B7F031C6D99743815E9991F49B618F2502CCD69D04ED03B6D`.
- Submitted `frontier-plus-2026-11-29T2348Z.csv` as Kaggle submission `59127778`; Kaggle returned public score 126,572. The public leader remained 123,500, leaving a 3,072-instruction gap. Top 1 was not reached.
- Atakan's multiplier, interface, joint, whole-graph, product-distance, reverse-bridge, tail-rollout, and cumulative-set probes on the top 20 headroom puzzles were valid but produced zero strict improvements. Full replay and source hashes are in `evals/frontier-refresh-2026-11-29T2348Z.json`.

## 2026-11-30 00:10 UTC — live candidate probe

- Checked the newest public kernel runs and refreshed direct submissions, including Asterios, Alex, Goodpjw, Ozertuu, and the latest public pool artifacts.
- Thirteen direct candidate CSVs replayed validly against the 1,000 scored puzzles. The Yusuke pool contributed 15,102 valid rows; its shortest per-puzzle projection scored 126,600.
- Merging the direct candidates with the 126,572 frontier reproduced the same output hash, `F564DE5E65B9360B7F031C6D99743815E9991F49B618F2502CCD69D04ED03B6D`, with zero strict improvements. No duplicate Kaggle submission was made.
- The public leader remained 123,500 at the live check, so the verified gap remains 3,072. Full probe hashes and kernel timestamps are in `evals/live-probe-2026-11-30T0010Z.json`.

## 2026-11-30 00:22 UTC — refresh and submit the 126,568 frontier

- Downloaded the newest complete outputs from the Asterios, Alex, Goodpjw, and Ozertuu kernels titled 126,570. All four candidates replayed validly across 1,000 puzzles; Goodpjw's regular and live-merge files and Ozertuu's file each scored 126,568, while Alex's scored 126,570.
- The exact merge moved from 126,572 to **126,568** instructions, saving four on `scored_0373` (205→204), `scored_0379` (104→103), and `scored_0734` (134→132). The output hash is `3B923115CCC9B649CE6950865ECCD1BDCDA600F629CB7C4DD03ED32FB9A2ACE3`.
- Submitted `frontier-plus-2026-11-30T0010Z.csv` as Kaggle submission `59130036`; Kaggle returned public score 126,568. The public leader remained 123,500, leaving a 3,068-instruction gap. Top 1 was not reached.
- The manifest now records 367 unique files across 501 candidate paths, with 134 duplicate paths omitted from build inputs. Full hashes, source timestamps, and row-level changes are in `evals/frontier-refresh-2026-11-30T0010Z.json`.
## 2026-11-30 01:10 UTC — refresh and submit the 126,566 frontier

- Refreshed the newest Alex, Asterios, Goodpjw, Hillside, Ishan, and Ozertuu public datasets. The Goodpjw 126,566 kernel output was also downloaded; its regular and live-merge files are byte-identical. Twelve complete candidate paths were replayed, six were byte-new, and six were duplicate paths retained for provenance.
- The exact merge moved from 126,568 to **126,566** instructions, saving two on `scored_0451` (108→106). Asterios, Goodpjw, Ishan, and Ozertuu independently contain the selected 106-instruction row. The output hash is `7DAB1AE60885BFCAFB04B2F253E152583A4FC16AC865ECAF9517E863B1FF4402`.
- Submitted `frontier-plus-2026-11-30T0052Z.csv` as Kaggle submission `59131504`; Kaggle returned public score 126,566. The public leader remained 123,500, leaving a 3,066-instruction gap. Top 1 was not reached.
- The manifest now records 373 unique files across 513 candidate paths, with 140 duplicate paths omitted from build inputs. Four incomplete Elias exports were recorded as excluded inputs. Full hashes, source timestamps, and row-level changes are in `evals/frontier-refresh-2026-11-30T0052Z.json`.

## 2026-11-30 02:54 UTC — refresh and submit the 125,303 frontier

- Refreshed the newest Alex, ByteTraveller, Georgy, Ishan, Ozertuu, and Suyongan public artifacts. Ten complete candidate paths were replayed, seven were byte-new, and three were duplicate paths retained for provenance. Alex, Ozertuu, and Suyongan independently published complete 125,303 portfolios.
- The exact merge moved from 126,566 to **125,303** instructions, improving 345 puzzles by a total of 1,263 instructions. The output hash is `B663CE340DF92599F516D45FB4E880BCD76D1670DDD1781DB0A69D5E14DF6A6B`.
- Submitted `frontier-plus-2026-11-30T0203Z.csv` as Kaggle submission `59134871`; Kaggle returned public score 125,303. The public leader remained 123,500, leaving a 1,803-instruction gap. Top 1 was not reached.
- The manifest now records 380 unique files across 523 candidate paths, with 143 duplicate paths omitted from build inputs. Full hashes, source timestamps, and all changed puzzle deltas are in `evals/frontier-refresh-2026-11-30T0203Z.json`.


## 2026-11-30 08:33 UTC — refresh and submit the 125,301 frontier

- Downloaded the latest Alex, Asterios, Elias, Hillside, Ishan, Ozertuu, Dennis, and kernel artifacts. Eight complete candidate CSVs were replayed; the Elias division export was excluded because six puzzle rows were missing.
- The shortest-valid merge improved the 125,303 frontier by two instructions on `scored_0001` and `scored_0002`, reaching **125,301**. The output SHA-256 is `EB03BA4131329A5D0A2D5BEE987C10EE6F1938C28418348FE6EC7BB341A0410B`.
- Submitted `frontier-plus-2026-11-30T0600Z.csv` as Kaggle submission `59148759`; Kaggle returned public score 125,301. The current public leader is 123,456, leaving a 1,845-instruction gap.
- Asterios `resynth`, DAG5, and `jointcut` on the 20 longest programs found zero strict improvements; the output remained valid at 125,301.


## 2026-11-30 14:28 UTC — latest public refresh to 125,289

- Downloaded the newest public Kaggle datasets from Alex, Asterios, Georgy, Goodpjw, Hillside, Ishan, Ozertuu, and Yusuke.
- Merged 14 complete, duplicate-free candidate files with the 125,301 frontier; all 1,000 selected programs passed exact replay.
- The frontier moved to **125,289 instructions**, saving 12 across 11 puzzles. The largest saving is `scored_0479` (106→104); the remaining ten changes save one instruction each.
- Output SHA-256: `4944A7175AB6033CB1509722BA0F3FF9CA7D366C364DD3AB2FBFCC38C724D5BE`. The public leader at the check was 123,400, leaving a 1,889-instruction gap.
- Submission is pending until the GitHub provenance PR is merged and the final artifact is revalidated.


## 2026-11-30 14:50 UTC — refresh to 125,288

- New Ishan, Asterios, Alex, Ozertuu, and Goodpjw datasets were merged with the 125,289 frontier.
- Exact replay stayed valid across 1,000 puzzles and saved one instruction on `scored_0549` (102 to 101).
- Output SHA-256: `B42543A28997624C137D54BA39CE67BF6E37B96890FF3B66BAE5540109C6EDBC`; Kaggle submission `59163024` returned 125,288.


## 2026-11-30 15:44 UTC — refresh to 125,287

- Goodpjw and Ozertuu kernel outputs independently supplied a valid 115-instruction program for `scored_0948`, one shorter than the 125,288 frontier.
- Exact replay is valid across all 1,000 puzzles; output SHA-256: `589C56A336677267EABFA1242A8087A3305849FBFAA496C51DE548DBA2A7EBE3`.
- Kaggle submission `59164911` returned 125,287.


## 2026-11-30 16:15 UTC — optimizer negative controls

- Rebuilt Goodpjw `elfopt.cpp` and ran 250 longest programs for 12 seconds each: zero strict improvements.
- Compiled Atakan public stages from the latest Goodpjw bundle (`frontier`, `interface_closure`, `target_blocks`) and ran longest/headroom subsets: zero strict improvements across all runs.
- Every generated portfolio remained exact-referee valid at 125,287; details are in `evals/optimizer-negative-2026-11-30T1615Z.json`.

## 2026-11-30 17:13 UTC — refresh to 125,286

- Latest Goodpjw/Ozertuu output saved one instruction on scored_0142 (106→105).
- Exact replay passed all 1,000 rows at **125,286**; SHA-256 C637C97DAAA217E9E9195519B9EA646BBB6528C796F77A8FD8E764C2985AE74.
- Kaggle submission 59167865 returned **125,286**, matching exact replay.
- Public leader remains 123,400; local gap is 1,886. Top 1 not reached.

## 2026-11-30 17:20 UTC — latest public refresh and leader artifact check

- Replayed seven complete fresh dataset/kernel outputs from Ishan, Alex, Asterios, Goodpjw, and Ozertuu; every file was valid and none beat the 125,286 frontier.
- Kaggle leaderboard moved to **123,397** (ghostmaxxx, submission `59168041`), leaving a gap of 1,889.
- Attempted to download the leader submission for row-level crossover; Kaggle API returned **403 Forbidden**, so no leader bytes were obtained or inferred.

## 2026-11-30 17:36 UTC — public refresh negative control

- Downloaded the newest public OpPrime kernel, Ishan dataset, Goodpjw kernel outputs, and Ozertuu kernel output.
- All five complete CSVs replayed validly across 1,000 puzzles at **125,286**; the exact merge remained byte-identical to the current frontier (`0C637C97DAAA217E9E9195519B9EA646BBB6528C796F77A8FD8E764C2985AE74`).
- No Kaggle submission was made because there was no strict improvement. The public leader remained 123,397 (`ghostmaxxx`, submission `59168041`); gap 1,889.
- Machine-readable provenance is in `evals/frontier-refresh-2026-12-01T1737Z.json`.

## 2026-11-30 17:53 UTC — refresh and submit 125,285

- New Asterios, Goodpjw, Ishan, and Ozertuu dataset versions independently supplied a 114-instruction program for `scored_0948`, one shorter than the 125,286 frontier.
- The exact merge is valid across all 1,000 puzzles at **125,285**; output SHA-256: `75F9C4DC09AB7CB290B89D3E2D42B20486B46F0987D6FC0F0D4112862B1C39CF`.
- Kaggle submission `59169264` returned **125,285**, matching exact replay. The public leader is 123,397, leaving a gap of 1,888; top 1 is not reached.
- Machine-readable provenance is in `evals/frontier-refresh-2026-12-01T1750Z.json`.

## 2026-12-01 18:45 UTC — post-frontier negative control

- Audited 14 candidate paths published after the 125,285 frontier: TKM factor search, Wang GPU recipe fusion, the newest Ishan/Ozertuu/Goodpjw/OpPrime/Georgy/Evgen outputs, and the Yusuke pool projection.
- Every complete Elf Calculator file was exact-replay valid. The best score stayed **125,285**; TKM scored 130,218, Wang scored 133,811, and the Yusuke shortest pool scored 125,288.
- A 13-row Jeminm file was rejected as incomplete. The downloaded Prvsiyan-square artifact was identified as a different competition and excluded. Alex's 18:30 run had no downloadable CSV; Asterios disabled submission writing.
- No Kaggle submission was made because there was zero strict improvement. Full hashes and replay results are in `evals/post-frontier-negative-2026-12-01T1845Z.json`.

## 2026-11-30 19:05 UTC — refresh to 125,284

- Downloaded the newest Goodpjw, Ozertuu, Alex, Asterios, Ishan, Georgy, and Yusuke public datasets with Kaggle CLI.
- Goodpjw and Ozertuu independently supplied `scored_0428` at 186 instructions, one below the 125,285 frontier.
- Merged portfolio passed exact replay for all 1,000 scored puzzles at **125,284**.
- Output SHA-256: `C81CB38FC50EDA8AE4D83A56635448C72AE80C74D83EEFAE569E45F3E2188B1A`.
- Submitted `frontier-plus-2026-12-01T2000Z.csv` as Kaggle submission `59171547`; Kaggle returned **125,284**.
- Current public leader is 123,390 (`ghostmaxxx`); gap is 1,894.


## 2026-11-30 20:20 UTC — elfopt headroom negative control

- Ranked the current 125,284 frontier by program length minus the target-count lower bound and tested the top 250 puzzles with Goodpjw `elfopt` (8 seconds per puzzle, 8 workers).
- Every generated portfolio remained exact-referee valid at **125,284**; no strict row improvement was found.
- The output was byte-identical to the frontier. Machine-readable details are in `evals/optimizer-negative-2026-12-01T2020Z.json`.

## 2026-11-30 21:20 UTC — triwalk headroom negative control

- Compiled the public Goodpjw triwalk.cpp source locally and ran 250 headroom-ranked scored puzzles for 8 seconds each with 8 workers.
- The exact replay remained valid at **125,284** with **0 strict improvements**; the output was byte-identical to the frontier.
- Details are in evals/optimizer-negative-2026-12-01T2120Z.json.


## 2026-11-30 21:45 UTC — leader artifact access audit

- Kaggle CLI leaderboard confirms `ghostmaxxx` at 123,390 and `wata` at 123,392.
- Searches for public datasets or kernels owned by the leader handles returned no downloadable artifacts; guessed dataset slugs returned 403 or not found.
- Web search found no row-level leader file. Keep the 125,284 frontier and continue with reproducible public-source search.


## 2026-12-01 23:59 UTC — independent SOL and pool-lineage negative controls

- SOL arithmetic optimizer (sol_tape, window_exact, graph_cut) replayed 24 focus puzzles from the 125,284 frontier using Goodpjw and Ozertuu donor programs. All 72 runs passed self-tests; the full exported portfolio replayed validly at 125,284 with zero strict improvements. Details: `evals/optimizer-negative-2026-12-02T0000Z.json`.
- A separate audit parsed 182,723 valid candidate rows from 18 pool/bank/lineage CSV files. The shortest row per puzzle never beat the frontier, so the merged score remained 125,284. Details: `work/pool-audit-2026-12-02.json`.
- A 250-puzzle headroom sweep with the independent value-DAG LNS engine also found zero strict improvements after 119 seconds; no candidate was exported.


## 2026-11-30 20:14 UTC — live leaderboard refresh

- Kaggle CLI reports `ghostmaxxx` at **123,386** and `wata` at **123,388**. The exact-valid local frontier remains **125,284**, so the current gap is **1,898**. Top 1 is not reached; no submission was made because the optimizer and pool audits found no strict improvement.

## 2026-12-02 00:45 UTC — workspace-wide candidate audit

- Scanned 509 unique candidate CSV files already present in the workspace. 496 complete portfolios passed exact replay, covering 496,000 rows.
- No candidate row was shorter than the exact-valid 125,284 frontier; the strict saving total was zero.
- Downloaded newest public kernel outputs from the merger, Alex, OpPrime, Avazaku, Elias, Hillside, ZhuRunda, and Viktor. The best outputs tied at 125,284.
- The user-provided leaderboard screenshot shows `ghostmaxxx` at 123,456, so the current gap is 1,828. The Kaggle CLI endpoint returned 403 during this check; no conflicting live score is claimed.
- No Kaggle submission was made. Machine-readable details are in `evals/public-refresh-negative-2026-12-02T0045Z.json`.

## 2026-12-02 00:55 UTC — frontier 125,283

- Latest Asterios/Goodpjw/Ozertuu/OpPrime public outputs replayed validly; the merged frontier saved one instruction on `scored_0081` (113→112).
- Exact replay passed all 1,000 rows at **125,283**. Output SHA-256: `BBA90F14EF4C0546C92AAD6E355FECD44DFE1724FFDFD408F13B51ED4475EBA3`.
- Submitted as Kaggle `59174880`; Kaggle returned **125,283**, matching exact replay.
- Latest CLI leaderboard: `ghostmaxxx` 123,386; `wata` 123,388; gap 1,897. Top 1 not reached.

## 2026-11-30 21:22 UTC — latest public refresh and harvest negative control

- Replayed eight newest downloadable kernel outputs. `dennis6886` matched the 125,283 frontier; the other complete outputs scored 125,284–125,290.
- Row-wise merged 19 complete candidate files with the exact-valid frontier. The merge stayed **125,283** with **0 strict row improvements**.
- Downloaded `mahdiseddigh/santa-2026-submission-harvest`, containing 78 unique historical submissions. 77 portfolios were exact-valid; the best scored 125,286 and no row beat the frontier.
- Exact replay of `work/frontier-plus-2026-12-02T0045Z.csv` remains valid at **125,283** across 1,000 puzzles. No Kaggle submission was made.
- Kaggle CLI leaderboard snapshot: `ghostmaxxx` **123,381**, `wata` **123,383**; verified gap **1,902**. Top 1 remains unreached.
- Machine-readable details: `evals/public-refresh-negative-2026-12-02T2122Z.json`; harvest details: `work/harvest-audit-20261202.json`.

## 2026-11-30 21:29 UTC — frontier peephole negative control

- Ran the existing target-branch pruning pass over all 1,000 frontier rows; exact replay stayed valid at **125,283** with zero changed rows.
- Ran a sound dead-write/liveness scan; it found **0** removable instructions.
- No candidate was exported or submitted. Machine-readable details are in `evals/peephole-negative-2026-12-02T2129Z.json`.

## 2026-11-30 21:43 UTC — Alex/Viktor/Ishan refresh negative control

- Downloaded the newest Alex Chilton and Viktor Barbarich kernel outputs plus current Ishan/Alex/Viktor datasets.
- All six complete artifacts replayed exact-valid at **125,283**. Row-wise merge found **0 strict improvements** and remained 125,283.
- No Kaggle submission was made because every candidate tied the frontier.
- Machine-readable details: `evals/public-refresh-negative-2026-12-02T2143Z.json`.

## 2026-11-30 21:54 UTC — frontier 125,282 and submission 59176615

- Goodpjw/Ozertuu's new 125,282 artifacts supplied `scored_0081` at 111 instructions, one below the 125,283 frontier.
- Exact row-wise merge passed all 1,000 puzzles at **125,282**. Output SHA-256: `2A969956096A496C59177B3FD23445207BC866E1F722AA7A504320AC7F4D159A`.
- Submitted as Kaggle **59176615**; Kaggle returned **125,282**, matching exact replay.
- Live leaderboard now shows `wata` **123,380**, `ghostmaxxx` **123,381**; verified gap **1,902**. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-02T2154Z.json`.

## 2026-11-30 22:11 UTC — frontier 125,281 and submission 59177126

- Asterios' refreshed `best_programs.csv` supplied `scored_0853` at 165 instructions, one below the 125,282 frontier.
- Exact replay passed all 1,000 puzzles at **125,281**. Output SHA-256: `FD4C8318B1BC8A1F7EA448D9FEF508B8D4674C2270D66CED2C7343C6CE7B15DC`.
- Submitted as Kaggle **59177126**; Kaggle returned **125,281**, matching exact replay.
- Live leaderboard shows `ghostmaxxx` **123,378** and `wata` **123,380**; the verified gap is **1,897**. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-02T2211Z.json`.

## 2026-11-30 22:29 UTC — frontier 125,277 and submission 59177557

- Jin's `our_programs.csv` supplied `scored_0081` at 110 instructions (111→110) and `scored_0895` at 108 (111→108).
- Exact replay passed all 1,000 rows at **125,277**. Output SHA-256: `b686ed666273c6dc0a70043dc541bd2ee3d0b12c6aeb126f95113ac79272a824`.
- Submitted as Kaggle **59177557**; Kaggle returned **125,277**, matching exact replay.
- Live leaderboard shows `ghostmaxxx` **123,378** and `wata` **123,380**; the verified gap is **1,899**. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-02T2229Z.json`.

## 2026-11-30 22:34 UTC — frontier 125,276 and submission 59177789

- Ozertuu's refreshed frontier supplied `scored_0895` at 107 instructions (108→107).
- Exact replay passed all 1,000 rows at **125,276**. Output SHA-256: `f6eb748145fea5b8b069464e7428f962f20e46e96ff414d0429386b2f44d65f6`.
- Submitted as Kaggle **59177789**; Kaggle returned **125,276**, matching exact replay.
- Live leaderboard shows `ghostmaxxx` **123,378** and `wata` **123,380**; the verified gap is **1,898**. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-02T2234Z.json`.

## 2026-12-01 08:42 UTC — frontier 125,269 and submission 59197798

- Fresh public kernels supplied `scored_0206` at 145 (149→145), `scored_0488` at 121 (122→121), `scored_0632` at 171 (172→171), and `scored_0853` at 164 (165→164).
- Exact replay passed all 1,000 rows at **125,269**. Output SHA-256: `b94fc7f6d07c8444c491ff26a4abce3bec736ad2ba988fa89b430c88658a2e8c`.
- Submitted as Kaggle **59197798**; Kaggle returned **125,269**, matching exact replay.
- Leaderboard snapshot shows `ghostmaxxx` **123,378** and `wata` **123,380**; verified gap **1,891**. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-01T0842Z.json`.

## 2026-12-01 09:18 UTC — whole-workspace harvest negative control

- Audited 450 SHA-256-unique loadable candidate CSVs from `data/raw` and `work/kaggle-refresh`; 12 duplicate-ID bank/pool files were skipped and recorded.
- The exact validator found zero invalid improving rows and zero strict row updates over 125,269.
- The rebuilt output stayed valid at 125,269; no duplicate Kaggle submission was made.
- Kaggle CLI leader snapshot: `ghostmaxxx` 123,300; verified local gap 1,969.
- Machine-readable details: `evals/harvest-all-20261201.json`.


## 2026-12-01 13:11 UTC — frontier 125,264 and submission 59207665

- Fresh public Kaggle artifacts supplied four strict savings over 125,269: `scored_0238` 133→131, `scored_0076` 136→135, `scored_0273` 167→166, and `scored_0316` 101→100.
- Exact replay passed all 1,000 rows at **125,264**. Output SHA-256: `1EE3393AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`.
- Submitted `merge-current-1210.csv` as Kaggle **59207665**; Kaggle returned **125,264**, matching exact replay.
- Kaggle CLI leader snapshot: `ghostmaxxx` **123,300**, `wata` **123,331**; verified gap **1,964**. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-01T1311Z.json`.


## 2026-12-01 13:28 UTC — public refresh negative control

- Replayed 12 fresh Kaggle kernel/dataset artifacts from Ishan, Jtheyogi Apex, Hillside, Sefa, Atlas, Elias, Alex, Evgen, Prvsiyan, and the public merger.
- Ishan, Apex, Hillside, Alex, and Prvsiyan tied the exact frontier at **125,264**; Sefa, Atlas, Evgen, and the merger scored 125,265; Elias scored 125,267; Raunak scored 175,817.
- Split and replayed the Apex 511-row lineage bank plus three alternative portfolios; no row was shorter than 125,264. Decompressed Prvsiyan's 1,000-row program bank; it was valid at 127,518 and supplied no strict row update.
- The merged portfolio stayed valid at **125,264** with zero strict row updates. No duplicate Kaggle submission was made.
- Machine-readable details: `evals/public-refresh-negative-2026-12-01T1328Z.json`.


## 2026-12-01 13:40 UTC — native optimizer negative control

- Ran the downloaded HYPERWALK v3 engine for 2 seconds per puzzle and the Triwalk engine for 8 seconds per puzzle on the 148 saturated/headroom-ranked scored puzzles.
- Both outputs were exact-referee valid at **125,264** with zero strict improvements; neither output changed the frontier.
- No submission was made. Details and output hashes are in `evals/optimizer-negative-2026-12-01T1340Z.json`.


## 2026-12-01 13:45 UTC — workspace-wide harvest audit

- Audited **461 SHA-256-unique complete candidate CSVs** across official raw data, all fresh Kaggle refresh folders, downloaded kernels, and the tracked public frontier archives.
- Twelve malformed bank/pool files with duplicate IDs were skipped; there were **0 invalid improving rows** and **0 strict row updates** over 125,264.
- The rebuilt portfolio stayed exact-valid at **125,264** with output hash `1ee3393af94d77efe6df2999f80aafdce27e61d32c808241eb51a490480a789c`.
- No duplicate Kaggle submission was made. Details: `evals/harvest-current-20261201.json`.


## 2026-12-01 13:50 UTC — full workspace harvest checkpoint

- Final audit scanned **571 SHA-256-unique complete CSV candidates** across all of `data/raw` and `work/`, including research archives and downloaded optimizer outputs.
- Twelve duplicate-ID bank/pool files were skipped; **0 invalid improving rows** and **0 strict row updates** were found over the 125,264 frontier.
- The rebuilt portfolio remained exact-valid at **125,264**. No duplicate Kaggle submission was made.
- Machine-readable details: `evals/harvest-workspace-20261201.json`.

## 2026-12-02 00:15 UTC — row-format audit wave

- Duplicate-bank audit scanned 1,200 unique files and 732,086 rows; no shorter valid row and no strict improvement.
- Partial-row audit scanned 783 CSV files and 732,086 rows; no shorter valid row and no strict improvement.
- JSON audit scanned 924 unique JSON files, 359 program maps, and 2,130 rows; no shorter candidate.
- Parquet/JSONL inventory and latest-batch audit (37 unique CSVs, 28,286 rows) likewise produced zero strict improvements.
- No submission was made. Machine-readable evidence: `evals/duplicate-bank-audit-20261202.json`, `evals/partial-row-audit-20261202.json`, `evals/json-program-audit-20261202.json`, `evals/noncsv-program-audit-20261202.json`, and `evals/latest-batch-audit-20261202.json`.
- The user-provided screenshot snapshot shows `ghostmaxxx` at 123,456; it is preserved separately from the 123,300 Kaggle CLI snapshot because the timestamps differ.

## 2026-12-02 02:30 UTC — congruence synthesis and fresh-kernel checkpoint

- Fresh kernels from Kalidenaiarys, Nikhil, and Rishabh were replayed exactly. Scores were 125,270, 125,301, 127,213, and 126,597; all were valid and supplied zero strict rows below the 125,264 frontier.
- `elfopt-latest` on the top 250 frontier rows at 4 seconds per row returned 250 valid rows, zero strict improvements, and score 125,264.
- `elf_congruence_generated` was run on the 50 longest rows with three configurations: `(width=4, order=2)`, `(width=3, order=0)`, and `(width=5, order=1)`. Each produced 50 valid rows, zero strict improvements, and score 125,264.
- No submission was made; the exact frontier remains unchanged. Machine-readable record: `evals/congruence-and-fresh-kernel-audit-20261202.json`.

## 2026-12-02 03:10 UTC — LNS and relink negative control

- Ran Prvsiyan's `lns.cpp` on the current frontier, not its older embedded bank: 30 longest rows, 20 seconds per row, four workers, deep mode, equal-cost probability 0.3. Result: 0 programs improved and 0 instructions saved.
- Ran the accompanying `relink.py` and `relink2.py` rewrite passes on the 50 longest current rows. All 50 outputs passed the exact validator; 0 errors and 0 strict improvements.
- Frontier remains 125,264; no submission was made. Machine-readable record: `evals/lns-relink-audit-20261202.json`.

## 2026-12-02 external-lineage and latest-kernel negative controls

- Audited 143 SHA-256-unique CSVs from the Hansen external research checkout, covering 5,266 partial/winner rows. Every row that could have beaten the 125,264 frontier was replay-valid when present; **0 strict row updates** were found.
- Downloaded 11 newly listed Kaggle kernel outputs (10 complete candidate files, 10,000 rows) from the current competition refresh. All candidates were exact-valid; **0 strict row updates** were found.
- Rebuilt portfolios stayed at **125,264** with output SHA-256 `1EE3393AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`. No duplicate submission was made.
- Evidence: `evals/hansen-partial-audit-20261202.json` and `evals/kaggle-refresh-audit-20261202.json`.

## 2026-12-02 Hansen native search checkpoint

- Compiled Hansen's Apache-2.0 `virtual.cpp` planner with MinGW GCC 16.1.0 and ran warm-start virtual search on the 250 longest current-frontier rows (`leaves=120`, `width=8`, `scan=2`, `joins=15949`, `style=4`, `tail=8`, 8 workers). All 250 outputs were valid; **0 strict improvements** and 0 instructions saved.
- Ran the anchored matrix reconstruction on 250 confident model rows (`variants=6`, 8 workers). All 250 outputs were valid; **0 strict improvements** and 0 instructions saved.
- Both outputs byte-replay to the existing 125,264 frontier; no submission was made. Evidence: `evals/hansen-native-search-audit-20261202.json`.

## 2026-12-02 newly listed artifact audit

- Replayed the refreshed Ishan frontier dataset, 77 complete Mahdi harvest portfolios, and Alex's latest kernel output against `work/merge-current-1210.csv`.
- The audit covered 79 SHA-256-unique complete portfolios and 79,000 rows. All improving candidates were valid; zero strict row updates were found.
- The rebuilt output remained byte-identical at 125,264 with hash `1EE339AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`. No duplicate Kaggle submission was made.
- Evidence: `evals/new-artifacts-audit-20261202.json`.

## 2026-12-01 16:42 UTC — HyperWalk lineage crossover negative control

- Compiled Jtheyogi's newer HyperWalk source with lineage crossover support.
- Converted 36 variant blocks from 31 saturated puzzles and 148 verified lineage programs into the engine's `V` value-set format.
- Ran 148 saturated puzzles with variants at 1 second/puzzle, combined variants plus lineage programs at 3 seconds/puzzle, and corrected seed sets at 2 seconds/puzzle; each run produced **0 strict improvements** and an exact-valid **125,264** portfolio.
- A 12-puzzle hard-row probe at 10 seconds/puzzle with alternative cooling and spare-value settings also produced **0 strict improvements**.
- Every rebuilt CSV was byte-identical to the baseline (`1EE339AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`), so no Kaggle submission was made.
- Machine-readable evidence: `evals/hyperwalk-lineage-audit-20261201.json`.

## 2026-12-01 16:52 UTC — post-1645 public refresh negative control

- Downloaded the new `ishankarnick/santa-2026-frontier-programs` dataset published at 16:45 UTC and replayed its 1,000-row submission.
- Downloaded the newest public kernel outputs from Alex Chilton's Rudolph allocator, Mahdi's public merger, and Farshid/OpPrime's six-program collection.
- Four complete portfolios and 4,000 rows were exact-valid; **0 strict row updates** beat the 125,264 frontier.
- The rebuilt portfolio stayed byte-identical to baseline (`1EE339AF94D77EFE6DF2999F80AAFDCE27E61D32C808241EB51A490480A789C`). No duplicate Kaggle submission was made.
- Machine-readable evidence: `evals/refresh-1645-audit-20261201.json` and `evals/refresh-1645-all-audit-20261201.json`.

## 2026-12-01 17:05 UTC — frontier refresh to 125,263

- Asterios's newest public kernel artifact supplied one strict improvement: `scored_0294` 143→142.
- Exact replay passed all 1,000 rows at **125,263 instructions**.
- Kaggle submission **59215390** returned **125,263**, matching local replay.
- Output SHA-256: `D849BEBF1490B66DB214728919E53CE38D3AC14444B8CC6E90CBFEDFDA18CA9`.
- Public CLI leader: `ghostmaxxx` 123,288; verified gap: 1,975. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-01T1657Z.json`.

## 2026-12-01 17:08 UTC — frontier refresh to 125,262

- Goodpjw's newest Triwalk artifact supplied one strict saving: `scored_0294` 142→141.
- Exact replay passed all 1,000 rows at **125,262 instructions**.
- Kaggle submission **59215775** returned **125,262**, matching local replay.
- Output SHA-256: `B8DD3179C828687D5A2F64287E830C35C02A19ED553910FCDBAFDF41D82C2C46`.
- Public CLI leader: `ghostmaxxx` 123,276; verified gap: 1,976. Top 1 remains unreached.
- Machine-readable provenance: `evals/frontier-refresh-2026-12-01T1707Z.json`.
## 2026-12-02 Goodpjw Triwalk hard-row audit

- Compiled the refreshed Goodpjw Triwalk source with `-O3 -march=native -std=c++20` using a work-copy `<cassert>` include.
- Ran the notebook profile for eight seconds on 80 longest frontier rows, including `scored_0294`; all 80 runs completed without an invalid emitted candidate and **0 strict improvements** were found.
- The frontier remains 125,262; no duplicate Kaggle submission was made.
- Evidence: `evals/triwalk-1713-audit-20261202.json` and `evals/scored-0294-all-files-audit-20261202.json`.

## 2026-12-02 — Hansen compressed JSON audit

- Decompressed and recursively scanned all 261 `work/external-research/hansen/**/*.json.gz` artifacts.
- Walked 4,413,679 JSON nodes and detected 1,026 program-shaped values, including nested `scored_####` maps and row records.
- Zero strict candidates were shorter than the exact-valid frontier of 125,262; zero valid row updates and zero instructions were saved.
- Revalidated the unchanged portfolio across all 1,000 puzzles at 125,262 (SHA-256 `B8DD3179C828687D5A2F64287E830C35C02A19ED553910FCDBAFDF41D82C2C46`).
- No Kaggle submission was made. Evidence: `evals/hansen-json-gz-audit-20261202.json`.

## 2026-12-02 — live leaderboard refresh after Hansen audit

- Kaggle CLI reports `ghostmaxxx` at **123,265** and `Smart Manoj` at **123,275**.
- The exact-valid local frontier remains **125,262**, leaving a verified gap of **1,997** instructions.
- Top 1 is not reached; no submission was made because the Hansen compressed-JSON scan found zero strict row updates.
- Evidence: `evals/leaderboard-refresh-20261202T1821Z.json`.

## 2026-12-02 — frontier refresh to 125,260

- Fresh Sefa HYPERWALK and Goodpjw DAG-LNS datasets supplied one strict exact-valid row improvement: `scored_0205` 120→118.
- The rebuilt portfolio passed exact replay for all 1,000 puzzles at **125,260**; SHA-256 is `3FE6D95205850BA9893F90DA9A70328EFD60B02C7F414F20E1BDA2B368D8329`.
- Kaggle submission **59220344** returned **125,260**, matching local replay. Evidence: `evals/frontier-refresh-20261202T1931Z.json`.

## 2026-12-02 — new-artifact audit at 125,260

- Audited 40 unique CSV artifacts from seven newly downloaded Kaggle datasets; one parse error, zero invalid shorter rows, and zero strict candidates.
- Evidence: `evals/frontier-audit-20261202T1934Z.json`.

## 2026-12-02 — HYPERWALK hotspot negative control

- Ran Sefa HYPERWALK on 25 manifest hotspot puzzles for 20 seconds per row with 8 workers.
- Output remained exact-valid and byte-identical at 125,260; zero strict improvements. Evidence: `evals/hyperwalk-hotspots-negative-20261202.json`.

## 2026-12-02 — frontier refresh to 125,259

- Latest Asterios and Goodpjw datasets supplied one strict exact-valid row improvement: `scored_0205` 118→117.
- The rebuilt portfolio passed exact replay for all 1,000 puzzles at **125,259**; SHA-256 is `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`.
- Kaggle submission **59221226** returned **125,259**, matching local replay. Evidence: `evals/frontier-refresh-20261202T1955Z.json`.
- Kaggle CLI leader remains `ghostmaxxx` at **123,123**; verified gap is **2,136**. Top 1 remains unreached.

## 2026-12-02 — RB-WRS negative control after 125,259

- Ran the native RB-WRS optimizer on the 100 longest rows for 20 seconds per row with 8 workers.
- Output was exact-valid at 125,260 and contained zero strict improvements over the 125,259 frontier; no submission was made. Evidence: `evals/rb-wrs-negative-20261202.json`.

## 2026-12-02 — new public artifact audit after 125,259

- Downloaded five newly listed Kaggle datasets: Arithmetic Atlas, Hillside Frontier, X-Ray Programs, Submission Harvest, and Viktor's explained programs.
- Audited 116 SHA-256-unique complete portfolios and 116,000 candidate rows against the exact-valid 125,259 frontier.
- All candidate rows were valid; zero strict row updates were found. The rebuilt output stayed byte-identical at 125,259. Evidence: `evals/new-public-audit-20261202.json`.

## 2026-12-02 — new kernel artifact audit after 125,259

- Downloaded ten newly listed Kaggle kernel outputs, including the latest Asterios, Goodpjw, Prvsiyan, Sefa, Hillside, Mahdi, OpPrime, and Viktor runs.
- Audited 9 SHA-256-unique complete portfolios and 9,000 candidate rows against the exact-valid 125,259 frontier.
- All candidate rows were valid; zero strict row updates were found. The rebuilt output stayed byte-identical at 125,259. Evidence: `evals/new-kernels-audit-20261202.json`.

## 2026-12-02 — Deterministic Atlas optimizer negative control

- Compiled Pablo Diego Pereira's new deterministic Atlas Solver locally with GCC 16.1.0 and `-O3 -march=native`.
- Ran its multi-bank optimizer on the 250 longest frontier rows for 626.33 seconds using one thread; all 250 emitted programs were exact-valid.
- The candidate matched the 125,259 frontier on every tested row: zero strict improvements and zero instructions saved. Evidence: `evals/atlas-optimizer-negative-20261202.json`.


## 2026-12-02 — Jtheyogi CO-BEAM and MEGA-LNS bounded probe

- Compiled the newly exposed Jtheyogi `co_beam.cpp` and `mega_lns.cpp` engines with GCC 16.1.0, `-O3 -std=c++20 -march=native`.
- CO-BEAM was run on the 40 longest frontier rows at width 16; all 40 emitted programs were exact-valid, but every candidate was longer than the 125,259 frontier.
- MEGA-LNS was run on the 20 longest rows with 12 coordinated rip trials; it emitted no candidate value set at or below the current instruction count (`best_delta` was 0 or positive on every row).
- No portfolio change and no Kaggle submission. Evidence: `evals/co-beam-negative-20261202.json`.

## 2026-12-02 — fresh public artifact audit

- Replayed the refreshed Ozertuu submission, Ishan dataset submission, and Ozertuu best-program dataset against the exact-valid 125,259 frontier.
- All 1,000 candidate rows were valid; zero strict row updates were found.
- The rebuilt output stayed byte-identical to the frontier (SHA-256 `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`). No duplicate Kaggle submission was made.
- Evidence: `evals/fresh-public-audit-20261202.json`.

## 2026-12-02 — Ishan 21:23 UTC refresh audit

- Replayed the newly updated `ishankarnick/santa-2026-frontier-programs` dataset against the exact-valid 125,259 frontier.
- All 1,000 candidate rows were valid; zero strict row updates were found.
- The rebuilt output stayed byte-identical to the frontier (SHA-256 `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`). No duplicate Kaggle submission was made.
- Evidence: `evals/fresh-ishan-2123-audit-20261202.json`.

## 2026-12-02 — Hansen native synthesis negative controls

- Compiled Hansen's `guided_helpers.cpp` and ran 30 forward beam trials across ten high-headroom rows with at most 16 targets, using variants 0, 1, and 2 at width 160. The solver expanded 598,317,982 nodes and found zero strict improvements; warm mode was excluded after the native guard rejected the full warm graph. Evidence: `evals/guided-helpers-negative-20261202.json`.
- Compiled Hansen's `offset_closure.cpp` and ran the bounded graph resynthesis adapter on ten rows. It explored 190 cases, including 138 full one-helper explorations; all ten rows replayed validly, with zero closure or graph improvements. Evidence: `evals/offset-closure-negative-20261202.json`.
- The exact-valid frontier remains 125,259 instructions with SHA-256 `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`. No Kaggle submission was made.

## 2026-12-02 — Hansen cluster, factor, and hypergraph negative controls

- `cluster_exchange.cpp` examined 160 groups across the five longest rows with width 6 and depth 3; 78 native synthesis attempts produced no candidate patches. Evidence: `evals/cluster-exchange-negative-20261202.json`.
- `factor_resynthesis.cpp` generated 83 patches across ten multiplication-heavy rows. All ten rows remained exact-valid, but no patch shortened its parent. Evidence: `evals/factor-resynthesis-negative-20261202.json`.
- `hypergraph.cpp` ran 36 trials with core 96, bridges 24, and six variants on ten multiplication-heavy rows. All rows were exact-valid with zero physical gains and zero logical graph potential. Evidence: `evals/hypergraph-negative-20261202.json`.
- The exact-valid frontier remains 125,259 instructions with SHA-256 `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`. No Kaggle submission was made.


## 2026-12-02 — Ishan 22:12 UTC refresh negative control

- Downloaded the newly updated `ishankarnick/santa-2026-frontier-programs` dataset (artifact timestamp 2026-12-01 22:12:55 UTC).
- Replayed all 1,000 candidate rows against the exact-valid 125,259 frontier; all improving candidates were valid, but there were **0 strict row updates**.
- The rebuilt portfolio stayed byte-identical at 125,259 with SHA-256 `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`.
- No Kaggle submission was made. Evidence: `evals/ishan-refresh-2212-negative-20261202.json`.


## 2026-12-02 — Ishan 22:29 UTC refresh negative control

- Re-downloaded the superseding `ishankarnick/santa-2026-frontier-programs` artifact (updated 2026-12-01 22:29:15 UTC).
- Replayed all 1,000 candidate rows against the exact-valid 125,259 frontier; all rows were valid and there were **0 strict row updates**.
- The rebuilt portfolio stayed byte-identical at 125,259 with SHA-256 `5B8BAC737F4ED12B55F0CEB37F3E25CC138B6989385947AD1405C50743A0577D`.
- No Kaggle submission was made. Evidence: `evals/ishan-refresh-2229-negative-20261202.json`.

## 2026-12-02 — Goutam decoupled SLP adapter negative controls

- Safely extracted the reusable generator/scheduler from `work/kernel-source-20261202/goutam/decoupled-slp-synthesisandregisterconstrained-dag.py`, excluding Kaggle bootstrap imports and top-level execution.
- The direct shared-base/factor synthesis probe covered the 20 longest frontier rows. All 20 candidates were exact-valid, but every candidate was longer than the frontier (630–685 versus 232–266 instructions); zero strict updates.
- A second 50-row probe canonicalized existing frontier programs into value DAGs. One graph-level reduction appeared, but the generic 48-register scheduler could not emit a legal program for any tested high-pressure row; zero valid candidate rows and zero strict updates.
- Evidence: `evals/goutam-adapter-negative-20261202.json` and `evals/goutam-frontier-canonicalization-negative-20261202.json`.
- Live Kaggle CLI leader is `ghostmaxxx` at 123,123; exact local frontier remains 125,259, gap 2,136. No duplicate submission was made.

## 2026-12-02 — live leaderboard metadata correction

- Corrected the UTC timestamp on `evals/leaderboard-refresh-20261202T0000Z.json` to the captured Kaggle CLI check at 2026-12-01 23:01:31 UTC.
- Updated `evals/current-baseline.json` to point at that snapshot: `ghostmaxxx` 123,123, local frontier 125,259, verified gap 2,136, top 1 false.
## 2026-12-02 — Georgy cold low-Jaccard recombination negative control

- Selected 16 cold puzzles (`cold=1`) with a Georgy bank alternative at minimum `value_jaccard_to_best <= 0.2`, prioritised by `gap_to_lower_bound`.
- Fed rank-2/rank-3 bank variants into the isolated native LNS plus CP-SAT recombination runner: 41 LNS start blocks, 15 puzzles with bank recipes, 12 seconds LNS and 18 seconds CP-SAT per row.
- The candidate was exact-valid at 125,259, semantically identical to the baseline, and supplied 0 strict row updates.
- Evidence: `evals/georgy-cold-low-jaccard-negative-20261202.json`. No Kaggle submission was made.

## 2026-12-02 — newest public artifact harvest negative control

- Re-audited the latest Ishan frontier dataset, Mahdi submission harvest, and Georgy tracker artifacts: 113 SHA-256-unique complete portfolios.
- All improving candidates were valid; zero strict row updates were found. The rebuilt output remained 125,259 with the baseline SHA-256.
- Evidence: `evals/newest-public-audit-20261202.json`. No Kaggle submission was made.

## 2026-12-02 — frontier refresh to 125,258

- Fresh Prvsiyan kernel output supplied one strict exact-valid row improvement: `scored_0895` 107→106.
- The rebuilt portfolio passed exact replay for all 1,000 puzzles at **125,258** instructions; SHA-256 is `8A0D649B19AB67289E390E3F1472B0CE712E39FBF1CB804FA4DF543B9171C04A`.
- Kaggle submission **59233853** returned **125,258**, matching local replay.
- The current CLI leader remains `ghostmaxxx` at **123123**; the verified gap is **2135**. Top 1 remains unreached.
- Evidence: `evals/prvsiyan-latest-audit-20261202.json` and `evals/frontier-refresh-20261202T0256Z.json`.

## 2026-12-02 — ZhuRunda/Ishan post-frontier negative control

- Audited the newly updated Ishan frontier dataset and ZhuRunda's `santa-2026-verified-frontier-cf-audit` kernel output after the 125,258 refresh.
- The two complete candidate portfolios were exact-valid across all 1,000 scored puzzles and supplied **0 strict row updates**.
- The rebuilt portfolio stayed byte-identical at **125,258** instructions with SHA-256 `8A0D649B19AB67289E390E3F1472B0CE712E39FBF1CB804FA4DF543B9171C04A`.
- ZhuRunda's notebook is an analysis/audit path that embeds the same frontier; it did not expose a new synthesis/search state.
- Evidence: `evals/post-125258-zhu-ishan-audit-20261202.json`. No Kaggle submission was made.


## 2026-12-02 � Mahdi/Ishan 03:23�03:32 UTC refresh negative control

- Downloaded the newly updated `mahdiseddigh/santa-2026-submission-harvest` dataset (updated 03:32:27 UTC) and `ishankarnick/santa-2026-frontier-programs` dataset (updated 03:23:45 UTC).
- Audited 112 SHA-256-unique complete portfolios against the 125,258 frontier; all improving candidates were valid and there were **0 strict row updates**.
- The rebuilt portfolio remained valid at **125,258** with the baseline SHA-256. No Kaggle submission was made.
- Evidence: `evals/post-125258-mahdi-ishan-refresh-20261202.json`.


## 2026-12-02 � Navneet beam/dictionary solver probe

- Pulled `navneetprabhat/santa-2026-beam-dictionary-explained`, whose notebook contains a distinct backward beam/dictionary C++ solver rather than an audit-only merge.
- Ran its `w100 a0.18 64/96` and `w30 a0.18 64/112` configurations on the 100 longest/headroom-heavy frontier puzzles. Every generated row tied or exceeded the 125,258 frontier; **0 strict row updates**.
- The public kernel output is 125,271, also weaker than the frontier. No submission was made.
- Evidence: `evals/post-125258-live-kernels-20261202.json`.


## 2026-12-02 � 05:39�05:50 UTC fresh-lineage audit

- Downloaded the updated Ishan frontier dataset (05:50:53 UTC) and fresh Sharad v65, Kaliden register-rewrite, and Masakane hidden-family kernels.
- Audited 2 SHA-256-unique complete portfolios; all candidate rows were valid and there were **0 strict updates** over 125,258. Sharad v65's own log also reports 125,258 after merge and polish.
- The rebuilt portfolio remained byte-identical at **125,258**; no Kaggle submission was made.
- Evidence: `evals/post-125258-kaliden-sharad-masakane-ishan-20261202.json`.


## 2026-12-02 � 06:00 UTC leaderboard snapshot

- Pinned Mahdi's 06:00:48 UTC leaderboard snapshot, updated at 06:01:05 UTC.
- `ghostmaxxx` remains first at **123,123**; `Smart Manoj` is second at **123,176** and `wata` third at **123,269**.
- Against the exact-valid local frontier of **125,258**, the verified gap is **2,135**. Top 1 remains unreached.
- Evidence: `evals/leaderboard-refresh-20261202T0600Z.json`.
## 2026-12-02 — 07:35 UTC fresh Kaggle artifact audit

- Replayed 11 newly downloaded public portfolios from the latest Kaggle kernel runs. Every portfolio was exact-valid across all 1,000 scored puzzles.
- Candidate scores ranged from 125,258 to 125,290. The shortest-valid merge selected the existing 125,258 frontier for all 1,000 rows; **0 strict row improvements** were found.
- Fresh source output: `evals/fresh-kaggle-artifact-audit-20261202T0735Z.json`.
- Kaggle CLI leaderboard at 07:31 UTC: `ghostmaxxx` 123,112, `Smart Santa 🎅` 123,122, `wata` 123,269. The verified local gap is 2,146 instructions; top 1 has not been reached.
## 2026-12-02 — 07:58 UTC Alex refresh and leaderboard update

- Alex Chilton's completed kernel output replayed exact-valid at **125,258**. Its `rudolph.cpp` is source-identical to the downloaded Sharad v65 implementation; the comparison found **0 strict rows** and no new search state.
- Kaggle CLI at 07:50 UTC reports `ghostmaxxx` **123,100**, `Smart Santa 🎅` **123,110**, and `wata` **123,269**. The verified local gap is **2,142** instructions; top 1 remains unreached.
- Evidence: `evals/alex-rudolph-refresh-20261202T0758Z.json` and `evals/leaderboard-refresh-20261202T0750Z.json`.
## 2026-12-02 — frontier refresh to 125,256

- Goodpjw and Ozertuu public artifacts supplied two strict exact-valid row improvements: `scored_0015` 206→205 and `scored_0802` 160→159.
- The rebuilt portfolio passed exact replay for all 1,000 scored puzzles at **125,256 instructions**. SHA-256: `847E8AEA89668541D5A676E22B315D673C9BDA826A51C1B022363FB081C56249`.
- Kaggle submission **59244197** returned **125,256**, matching local replay.
- The latest public leader is `ghostmaxxx` at 123,100; the verified gap is 2,156 instructions. Evidence: `evals/frontier-refresh-20261202T0812Z.json`.

## 2026-12-02 12:53 UTC — frontier 125,252

- Fresh post-08:12 Kaggle kernels supplied four strict exact-valid rows: `scored_0444` (230→229), `scored_0528` (123→122), `scored_0924` (102→101), and `scored_0960` (108→107).
- Exact replay passed all 1,000 rows at **125,252 instructions**; output SHA-256 is `81CCB4FC85F1FF7FF2E9333012337A0103F1BAE5A292CD9CB11473C7C1E5BA5C`.
- Kaggle submission **59254715** is COMPLETE at **125,252**, matching local replay.
- CLI leaderboard at 12:53:45 UTC reports `ghostmaxxx` **123,054**, `Smart Santa 🎅` **123,064**, and `wata` **123,269**; the verified gap is **2,198**. Top 1 remains unreached.
- Evidence: `evals/frontier-refresh-20261202T1253Z.json` and `evals/leaderboard-refresh-20261202T1253Z.json`.

## 2026-12-02 13:05 UTC — frontier 125,251

- Goodpjw and Ozertuu independently supplied the same strict exact-valid row: `scored_0281` (166→165).
- Exact replay passed all 1,000 rows at **125,251 instructions**; output SHA-256 is `835f19f2ba1317c8ddf75d29062e2f40c29429778d5a7249be3cb5f3f19ef0e6`.
- The latest CLI leader is `ghostmaxxx` at 123,054; the verified local gap is 2,197. Top 1 remains unreached.
- Evidence: `evals/frontier-refresh-20261202T125251Z.json`.
- Kaggle submission **59256039** completed at **125,251**, matching exact replay.
## 2026-12-02 14:08 UTC — Atlas bounded probe negative control

- Ran the independent Atlas SOL Arithmetic Optimizer on 8 focus puzzles with five engines at 0.5 seconds per engine (40 search runs).
- All 1,000 exported rows replayed validly; the candidate stayed at **125,251** with **0 strict improvements** and no submission.
- Evidence: `evals/atlas-probe-negative-20261202T1408Z.json`.

## 2026-12-02 16:17 UTC — harvest CLI refresh

- Downloaded the updated `mahdiseddigh/santa-2026-submission-harvest` dataset and the `farshidamira/opprime-six-public-programs-in-1-place` kernel output.
- Ran the parameterized `tools/harvest_audit.py` against 133 SHA-256-unique complete portfolios, using `work/refresh-125251/merge-125251.csv` as the exact-valid frontier.
- All selected output rows remained exact-valid at **125,251**; there were **0 strict row updates**, **0 invalid shorter rows**, and the rebuilt output hash matched the frontier: `835f19f2ba1317c8ddf75d29062e2f40c29429778d5a7249be3cb5f3f19ef0e6`.
- Evidence: `evals/harvest-20261202T2257Z.json`. No duplicate Kaggle submission was made.

## 2026-12-02 16:34 UTC — X-Ray and fresh-kernel harvest negative control

- Audited the X-Ray dataset plus Mahdi, W14, and Rahul kernel outputs against the exact-valid 125,251 frontier.
- The parameterized audit found 14 SHA-256-unique complete portfolios; all selected rows were exact-valid, with **0 strict row updates** and **0 invalid shorter rows**.
- The rebuilt output stayed byte-identical to the frontier (`835f19f2ba1317c8ddf75d29062e2f40c29429778d5a7249be3cb5f3f19ef0e6`). No duplicate Kaggle submission was made.
- Evidence: `evals/harvest-20261202-new.json`.

## 2026-12-02 17:54 UTC — frontier 125,249

- Fresh Raunak, Asterios, Ozertuu, and Goodpjw artifacts supplied two strict exact-valid reductions for `scored_0159` (203→202→201).
- Exact replay passed all 1,000 rows at **125,249 instructions**; output SHA-256 is `ea77d5f34a8730fcd2738ad1b8bb751125df9b120297f114fc1d3aa016377e04`.
- Kaggle submission **59265171** completed at **125,249**, matching local replay. CLI leader `ghostmaxxx` was 123,021; verified gap 2,228. Top 1 remains unreached.
- Evidence: `evals/frontier-refresh-20261202T1754Z.json` and `evals/harvest-20261203-new.json`.


## 2026-12-02 18:14 UTC — frontier 125,248

- Alex Rudolph supplied one strict exact-valid reduction for `scored_0698` (204→203).
- Exact replay passed all 1,000 rows at **125,248 instructions**; output SHA-256 is `8577ac6f76c14dcc889f4e6d7c90a4b7bda902303719625194801f6c33cb4941`.
- Kaggle submission **59266004** completed at **125,248**, matching local replay. CLI leader `ghostmaxxx` was 123,021; verified gap 2,227. Top 1 remains unreached.
- Evidence: `evals/frontier-refresh-20261202T1814Z.json` and `evals/harvest-20261203-followup.json`.

## 2026-12-02 18:32 UTC — latest artifact negative control

- Audited refreshed Ishan, Apex, Goodpjw, and Ozertuu artifacts against the exact-valid 125,248 frontier.
- Five complete portfolios were replayed; all selected rows were valid, with **0 strict row updates** and **0 invalid shorter rows**.
- The rebuilt output stayed byte-identical to the frontier (`8577ac6f76c14dcc889f4e6d7c90a4b7bda902303719625194801f6c33cb4941`). No duplicate Kaggle submission was made.
- Evidence: `evals/harvest-20261203-latest.json`.
## 2026-12-03 — Atakan v15 frontier practice-first probe

- Practice full replay: 200/200 valid, 70 strict row improvements, 111 instructions saved (32,649 → 32,538).
- Scored holdout replay: 1,000/1,000 valid, 0 strict row improvements; candidate tied the 125,233 parent byte-for-byte.
- No Kaggle submission was made. The experiment is a negative control on the scored frontier.
- Evidence: `evals/atakan-v15-practice-scored-20261203.json`.


## 2026-12-03 — fresh-first triwalk negative control

- Ran 36 exact-search jobs across the 12 puzzles changed by the 125,233 frontier.
- Used three fresh-first configurations (balanced, deep, and wide) at 20 seconds per job; all emitted programs were replay-safe or tied the input.
- Found **0 strict row improvements** and kept the frontier unchanged. No duplicate Kaggle submission was made.
- Evidence: evals/fresh-first-triwalk-negative-20261203.json.


## 2026-12-03 — Atakan current-changed negative control

- Replayed Atakan native frontier, interface-closure, and block profiles on the 12 puzzles changed by the 125,233 Rudolph frontier.
- Ran 36 jobs total; all outputs were exact-valid and tied the parent. **0 strict row updates** and 0 invalid rows.
- The shared profile was excluded because it emits a different output format; it was not counted as evidence.
- Evidence: evals/atakan-current-changed-negative-20261203.json.


## 2026-12-03 — Ishan 03:11 UTC dataset refresh

- Downloaded the newly updated ishankarnick/santa-2026-frontier-programs dataset and audited its complete submission against the exact-valid 125,233 frontier.
- The single candidate portfolio was valid with **0 strict row updates**; rebuilt output remained byte-identical.
- No duplicate Kaggle submission was made.
- Evidence: evals/harvest-20261203-ishan-0311.json.


## 2026-12-03 — eldlabl fresh-kernel frontier refresh

- Downloaded five current Kaggle kernel outputs (Alex, Eldlabl, Sharad, Masakane, and Amanatar) and deduplicated four complete portfolios.
- The exact harvest audit found one strict, validator-valid reduction: `scored_0953` 171 → 170.
- Exact replay passed all 1,000 scored puzzles at **125,232 instructions**; output SHA-256 is `70d0d3c899b01b0ba25d0b6df69b0901659118b3dc5b546a1046e875c1469149`.
- Kaggle submission **59283913** completed with public score **125,232**, matching exact replay.
- The visible CLI leader is `ghostmaxxx` at **122,977**; the verified gap is **2,255 instructions**. Top 1 remains unreached.
- Evidence: `evals/harvest-20261204-kernels-new.json`.


## 2026-12-03 — post-125232 kernel and harvest sweep

- Downloaded the newest Raunak, ZhuRunda, Dennis, Navneet, and Mahdi artifacts after the 125,232 refresh.
- Accepted **143 complete portfolios** after exact-ID filtering; 3 partial/unknown-ID files were skipped. All selected rows were exact-valid and supplied **0 strict updates** over 125,232.
- The rebuilt output stayed at 125,232; no duplicate Kaggle submission was made.
- Evidence: `evals/harvest-20261204-postmerge.json`.



## 2026-12-03 — Elias 04:09 UTC post-frontier audit

- Downloaded the newly completed `b05204047elias/santa-2026-1-in-3-puzzles-overshoot-its-target` output.
- Exact-ID audit accepted one complete portfolio; all rows were valid and supplied **0 strict updates** over 125,232.
- No duplicate Kaggle submission was made. Evidence: `evals/harvest-20261204-elias.json`.`r`n
## 2026-12-03 — live public-kernel wave

- Downloaded and exact-audited the newest available Elf Forge, Fire_Fir, Junmiaotiao, Masakane, and Mahdi outputs against 125,230.
- Four complete portfolios were accepted; all selected rows were valid, with 0 strict updates.
- No duplicate Kaggle submission was made. Evidence: `evals/harvest-20261203-live.json`.


## 2026-12-03 — register-wall and partial-bank follow-up

- Rechecked the 2,114-row register-wall bank individually; every parsed row was valid, with 0 strict updates over 125,230.
- Enumerated algebraic rewrites over the highest-pressure 160 scored rows; one shorter graph was found but could not be packed into 48 registers, leaving 0 strict exact-valid updates.
- Fresh Kaggle CLI leaderboard snapshot: Smart Santa 122,651, ghostmaxxx 122,652, wata 123,206; verified local gap 2,579. No submission.
- Evidence: `evals/partial-bank-audit-20261203.json`, `evals/register-wall-rewrite-20261203.json`, `evals/leaderboard-refresh-20261203T1415Z.json`.
### 2026-12-03 — low-Jaccard shared-trunk recombination negative control

A sequential CP-SAT recombination probe used four loadable submission banks plus the 125,230 frontier on the ten thickest-ice rows (`scored_0183`, `scored_0218`, `scored_0069`, `scored_0744`, `scored_0051`, `scored_0729`, `scored_0405`, `scored_0321`, `scored_0450`, `scored_0774`). Cross-recipes and bridge-recipes were enabled with a 10-second per-row limit and exact 48-register scheduling. Every solver objective tied the current row length; no shorter exact-valid program was produced, so strict updates and total gain were both zero. No submission was made. Evidence: `evals/low-jaccard-recombination-20261203.json`.

### 2026-12-03 — second live-kernel wave negative control

Seven fresh public candidate artifacts (Sharad v66, Sefa beam-dict, Pablo, Hyzentech, Ghazaros, Subrata, and Linjunren W14b) were exact-audited against the 125,230 frontier. All accepted rows were valid and yielded zero strict updates; the frontier stayed unchanged and no submission was made. Evidence: `evals/harvest-20261203-wave2.json`.

### 2026-12-03 — frontier 125,229

The refreshed Ishan frontier dataset supplied one strict exact-valid saving on `scored_0953` (170→169). Evgeny Atlas, Sefa HYPERWALK, and Alex Rudolph artifacts were audited in the same batch and supplied no additional strict rows. Exact replay passed all 1,000 rows at **125,229**; Kaggle submission **59308881** returned **125,229**. The live leader is Smart Santa at **122,651**, leaving a verified gap of **2,578**. Evidence: `evals/live-refresh-20261203.json`, `evals/leaderboard-refresh-20261203T1551Z.json`.


## 2026-12-03 — 16:26 UTC post-frontier artifact wave

- Downloaded Mahdi's updated `santa-2026-submission-harvest` dataset and the newest Alex, Avazaku, Amer, Mahdi, ZhuRunda, Jinusun, and Pablo public kernel outputs.
- Exact-ID audit covered **159 SHA-256-unique complete portfolios** from the harvest plus four fresh complete kernel outputs; incomplete/unknown-ID files were skipped and no candidate row was invalid.
- Every accepted row remained at or above the verified 125,229 frontier; strict exact-valid updates: **0**. The rebuilt output stayed valid at 125,229 with SHA-256 `b46e0d057e71c674bd8e0a0567852964fd56ca5b728f04e8da5f67fd74ec9ad3`.
- Fresh Kaggle CLI snapshot: Smart Santa 122,651, ghostmaxxx 122,652, wata 123,183; verified local gap 2,578. No duplicate submission was made.
- Evidence: `evals/live-refresh-20261203-harvest-wave.json`, `evals/live-refresh-20261203-new-kernels.json`, `evals/live-refresh-20261203-ozertuu-asterios.json`, and `evals/leaderboard-refresh-20261203T1626Z.json`.


## 2026-12-05 — frontier 125,176

- Downloaded 20 complete public portfolios from the newest Goodpjw, ByteTraveller, Alex, Asterios, Jinusun, ELDLABL0, Georgy, Ozertuu, Mirza, Evgeny, ZhuRunda, Mahdi, Kindasomethin, Shadesh, Avazaku, Jakiduy, Raunak, and Sharad outputs.
- Exact-ID audit found 0 invalid candidate rows and **24 strict updates**, all supplied by Goodpjw's 125,176 artifact.
- Exact replay passed all 1,000 rows at **125,176**; output SHA-256 `7ffcdcfeb00fb71607433942f748f1a0581d57eeb9bc6c94f59a29b1391aab29`. Kaggle submission **59399620** returned **125,176**.
- CLI leaderboard snapshot: Smart Santa 122,607, ghostmaxxx 122,608, wata 122,846; verified local gap 2,569. No top-1 claim.
- Evidence: `evals/live-refresh-20261205-wave.json`, `evals/leaderboard-refresh-20261205T1542Z.json`, and `evals/current-baseline.json`.

## 2026-12-05 — leaderboard refresh

- Rechecked the public leaderboard with the Kaggle CLI at 19:22 UTC. The visible top three stayed at 122,607, 122,608, and 122,846; the exact-valid local frontier remains 125,176, with a verified gap of 2,569 instructions. No duplicate submission was made.
- Evidence: `evals/leaderboard-refresh-20261205T1922Z.json`.

## 2026-12-06 — frontier 125,137

- Downloaded 15 newest public kernel outputs from the 06:08–06:41 UTC wave and exact-ID audited 17 complete candidate portfolios. There were 0 invalid candidate rows and **29 strict updates**: 28 from Alex's Rudolph output and one from Goodpjw.
- Exact replay passed all 1,000 rows at **125,137**; output SHA-256 is `726369b988ff8879cc6a3c7f507a79585d98e48bb30a09a24abf4cadc1d2b185`. Kaggle submission **59428717** returned **125,137**.
- Fresh CLI leaderboard snapshot: Smart Santa 122,596, ghostmaxxx 122,597, wata 122,750; verified local gap 2,541. No top-1 claim.
- Evidence: `evals/live-refresh-20261206-wave.json`, `evals/leaderboard-refresh-20261206T0725Z.json`, and `evals/current-baseline.json`.

## 2026-12-06 — frontier 125,129

- Downloaded the next 12 public kernel outputs from the 07:33–08:08 UTC wave and exact-ID audited 26 complete candidate portfolios. There were 0 invalid candidate rows and **5 strict updates**: four from ELDLABL0 and one from Goodpjw.
- Exact replay passed all 1,000 rows at **125,129**; output SHA-256 is `23837a57a0383b5bfee97c67ba298a0d8ecacd14fe90fcaf529bd1628fbf9360`. Kaggle submission **59438040** returned **125,129**.
- Fresh CLI leaderboard snapshot: Smart Santa 122,596, ghostmaxxx 122,597, wata 122,750; verified local gap 2,533. No top-1 claim.
- Evidence: `evals/live-refresh-20261206-wave2.json`, `evals/leaderboard-refresh-20261206T1118Z.json`, and `evals/current-baseline.json`.

## 2026-12-06 — frontier 125,113

- Downloaded the newest public kernel outputs and refreshed frontier pools, then exact-ID audited 314 SHA-256-unique complete portfolios. Thirty-three incomplete/non-submission files were skipped; all accepted rows were valid and **1 strict update** remained: Alex Rudolph's `scored_0154` (149→148).
- Exact replay passed all 1,000 rows at **125,113**; output SHA-256 is `2fc62ca1252a0c5d1d72cb71a4b7b9bf58ca6ec7985a9af079590890682e0bd3`. Kaggle submission **59444460** returned **125,113**.
- Fresh CLI leaderboard snapshot: Smart Santa 122,596, ghostmaxxx 122,597, wata 122,750; verified local gap 2,517. No top-1 claim.
- Evidence: `evals/live-refresh-20261206-wave3.json`, `evals/leaderboard-refresh-20261206T1412Z.json`, and `evals/current-baseline.json`.

## 2026-12-06 — frontier 125,098

- The new Kindasomethin checkpoint harvest supplied 11 strict exact-valid rows, lowering the frontier from 125,113 to 125,099. Seven kernel artifacts from five public sources then supplied one more row from Alex Chilton (`scored_0424`, 194→193), lowering the frontier to 125,098.
- Both replays passed all 1,000 rows; Kaggle submissions **59458485** and **59458570** returned 125,099 and 125,098.
- Fresh CLI leaderboard snapshot: Smart Santa 122,585, ghostmaxxx 122,586, wata 122,680; verified local gap 2,513. No top-1 claim.
- Evidence: `evals/live-refresh-20261206-wave4.json`, `evals/live-refresh-20261206-wave5.json`, `evals/leaderboard-refresh-20261206T2057Z.json`, and `evals/current-baseline.json`.
## 2026-12-06 — frontier 125,096

- Downloaded the nine newest public kernel outputs from the 21:33–22:01 UTC wave; eight complete CSV portfolios were accepted and one Alex output had no downloadable file.
- Exact-ID audit found **0 invalid candidate rows** and **2 strict updates** from Avazaku: `scored_0154` 148→147 and `scored_0531` 174→173.
- Independent replay passed all 1,000 scored puzzles at **125,096**; output SHA-256 is `246ab588130794b6fe6ae8004ace977d60f9e5599a433cd15fd0c2fae0a6f98b`.
- Kaggle submission **59460550** completed with public score **125,096**, matching exact replay.
- Fresh CLI leaderboard snapshot at 22:06 UTC: Smart Santa 122,585, ghostmaxxx 122,586, wata 122,680; verified gap **2,511**. Top 1 remains unreached.
- Evidence: `evals/live-refresh-20261207-new-kernels.json`, `evals/leaderboard-refresh-20261206T2206Z.json`, and `evals/current-baseline.json`.

## 2026-12-06 — post-125096 negative controls

- The 22:06–22:09 UTC kernel sweep downloaded three outputs; one unique submission CSV was exact-audited and supplied **0 strict updates** over 125,096. Two outputs were non-submission or byte-identical.
- A bounded native `elfopt` pass over the 50 longest frontier rows (2 seconds per row, 4 workers) returned **0 strict improvements** and a valid 125,096 portfolio.
- No duplicate Kaggle submission was made. Evidence: `evals/live-refresh-20261207-new-kernels2.json` and `evals/native-elfopt-20261206T2217Z.json`.

## 2026-12-06 — post-125096 dataset negative control

- Downloaded freshly updated Ishan, Viktor, and Prvsiyan datasets; four unique CSV portfolios were exact-audited and the refreshed Prvsiyan `programs.json.xz` map was converted to CSV and replayed.
- All selected rows were valid and supplied **0 strict updates** over 125,096. No duplicate Kaggle submission was made.
- Evidence: `evals/live-refresh-20261207-new-datasets.json` and `evals/live-refresh-20261207-prvsiyan-json.json`.
## 2026-12-06 22:50 UTC — beam-dictionary frontier update

- Refreshed kernels that ran through 22:44 UTC and audited three unique complete submission CSVs against the exact-valid 125,096 frontier.
- `sefacicek46/santa-2026-beam-dict-open-frontier-lb-125-095` supplied one strict exact-valid row: `scored_0154`, 147 → 146. The merged portfolio is valid on 1,000/1,000 puzzles at 125,095 instructions.
- Submission `59461725` returned public score 125,095. Output SHA-256: `ce19a0c88938549599ccf2256215b307a62735c262cb862699be4adbc69ae5cf`.
- Live CLI top 1 remains Smart Santa at 122,585; verified gap is 2,510. No claim of top 1.
- The latest Ishan/Kindasomethin/GPU-IO dataset sweep and GPU-IO row-wise audit found 0 strict updates. The bounded CPU/C++ engine wave compiled all 13 engines and found 0 wins.
- Evidence: `evals/live-refresh-20261207-latest-kernels.json`, `evals/live-refresh-20261207-latest-datasets.json`, `evals/live-refresh-20261207-gpu-io-rowwise.json`, `evals/live-refresh-20261207-late.json`, and `evals/leaderboard-refresh-20261207T2250Z.json`.

## 2026-12-07 09:10 UTC — leaderboard refresh

- Refreshed the public leaderboard with the Kaggle CLI after the 125,095 submission.
- The top three are Smart Santa 🎅 at 122,577, wata at 122,578, and ghostmaxxx at 122,586. The verified gap from the local exact-valid frontier is 2,518 instructions; top 1 remains unreached.
- No new portfolio was submitted in this refresh. Evidence: `evals/leaderboard-refresh-20261207T0910Z.json` and `evals/current-baseline.json`.
## 2026-12-10 17:24 UTC — frontier 124,819 and submission 59662862

- Refreshed 42 public kernels and 20 datasets published after the wave10 listing; 573 SHA-256-unique candidate files were audited.
- Alex Chilton's refreshed Rudolph artifact supplied 68 strict exact-valid reductions over the 124,924 frontier. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 scored puzzles at **124,819**. Output SHA-256: `676F300074D96F6FD5EDB571138531D6BC5EB3E2907FB9EF2FD5AD70ED308CDB`.
- Kaggle submission **59662862** returned **124,819**, matching local replay.
- The live leaderboard snapshot reports `Victor Mercklé` **122,284**, `Grinch's Ultimatum` **122,285**, and `wata` **122,299`; verified gap **2,535**. Top 1 remains unreached.
- Evidence: `evals/live-refresh-20261210-wave13.json`; raw listings, downloads, and generated CSVs remain ignored under `work/refresh-20261208-live/`.
## 2026-12-11 12:43 UTC — frontier 124,787 and submission 59702655

- Refreshed the wave14 public listings and retried 20 high-signal kernel outputs sequentially after concurrent download failures; 32 SHA-256-unique candidate files were audited.
- Alex Chilton's refreshed Rudolph dataset supplied 22 strict exact-valid reductions and its retried kernel output supplied 2 more. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 scored puzzles at **124,787**. Output SHA-256: `FD3BDB49EB10FD35E3E11694943892E70404E524B53DF9F1E693467A611D82BE`.
- Kaggle submission **59702655** returned **124,787**, matching local replay.
- The live leaderboard snapshot reports `Grinch's Ultimatum` **122,136**, `Victor Mercklé` **122,141**, and `wata` **122,282`; verified gap **2,651**. Top 1 remains unreached.
- Evidence: `evals/live-refresh-20261211-wave14.json`; raw listings, downloads, and generated CSVs remain ignored under `work/refresh-20261208-live/`.

## 2026-12-11 16:49 UTC — leaderboard refresh after submission

- Kaggle submission **59702655** remains **COMPLETE** at **124,787**; no duplicate submission was made.
- The public top three are `Grinch's Ultimatum` **122,120**, `Victor Mercklé` **122,125**, and `wata` **122,215**. The verified gap is **2,667** instructions; top 1 remains unreached.
- Evidence: `evals/leaderboard-refresh-20261211T1649Z.json`; raw CLI output remains ignored under `work/refresh-20261208-live/`.

## 2026-12-11 19:44 UTC — frontier 124,784 and submission 59716161

- The wave15 listing refresh found 32 changed kernels and 16 relevant changed datasets; 36 unique complete candidate files were audited.
- Alex Chilton's refreshed Rudolph dataset supplied `scored_0353` 137→135 and `scored_0475` 175→174. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,784**. Output SHA-256: `80253B9C15E5B0DDA12F4DAD375D877C6A1B9423E2B73374E3DAF122D31C870B`.
- Kaggle submission **59716161** returned **124,784**, matching local replay.
- The latest public top three are `Grinch's Ultimatum` **122,108**, `Victor Mercklé` **122,109**, and `wata` **122,215**. The verified gap is **2,676** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261211-wave15.json`, `evals/leaderboard-refresh-20261211T1944Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-11 20:17 UTC — frontier 124,783 and submission 59716943

- The wave16 listing refresh found 11 changed kernels and 8 changed datasets; 16 unique complete candidate files were audited.
- Goodpjw's refreshed DAG-LNS dataset supplied `scored_0344` 150→149. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,783**. Output SHA-256: `6DAC7B60C8DC2177A1653DA78D823E14CCF21672616366727432FDD427931567`.
- Kaggle submission **59716943** returned **124,783**, matching local replay.
- The latest public top three are `Grinch's Ultimatum` **122,106**, `Victor Mercklé` **122,107**, and `wata` **122,215**. The verified gap is **2,677** instructions; top 1 remains unreached.
- Bounded native `elfopt` over the 250 longest rows found 0 strict updates. Evidence: `evals/live-refresh-20261211-wave16.json`, `evals/native-elfopt-20261211T2017Z.json`, and `evals/leaderboard-refresh-20261211T2017Z.json`.
- A second bounded native `elfopt` pass over the 500 longest rows at 8 seconds per puzzle also found 0 strict updates. Evidence: `evals/native-elfopt-20261211T2051Z.json`.
- The native `triwalk` engine tested the same 500 longest rows at 8 seconds per puzzle and found 0 strict updates. Evidence: `evals/native-triwalk-20261211T2135Z.json`.

## 2026-12-11 20:13 UTC — wave17 negative control

- Replayed 7 changed kernels and 5 changed datasets against the 124,783 frontier; 6 unique complete candidate files were valid and supplied **0 strict updates**.
- No duplicate submission was made. Evidence: `evals/live-refresh-20261211-wave17-negative.json` and raw artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-11 21:40 UTC — frontier 124,782 and submission 59719192

- The wave19 listing refresh found 9 changed kernels and 7 changed datasets; 14 unique complete candidate files were audited.
- Alex Chilton's refreshed Rudolph dataset supplied `scored_0540` 155→154. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,782**. Output SHA-256: `E4FD285DEB400E65AC0DD7C103B7438CE0C6433461BC04EDD058E4438716CA3B`.
- Kaggle submission **59719192** returned **124,782**, matching local replay.
- The latest public top three are `Grinch's Ultimatum` **122,098**, `Victor Mercklé` **122,103**, and `wata` **122,215**. The verified gap is **2,684** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261211-wave19.json`, `evals/leaderboard-refresh-20261211T2140Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-12 06:20 UTC — wave20 negative control

- The wave20 listing refresh found 4 changed kernels and 3 changed datasets; 6 unique complete candidate files were audited.
- Every candidate row was valid, but no strict row update beat the 124,782 frontier. The merged output stayed byte-identical with SHA-256 `E4FD285DEB400E65AC0DD7C103B7438CE0C6433461BC04EDD058E4438716CA3B`.
- Independent replay passed all 1,000 rows. Submission `59719192` already contains this exact best hash, so no duplicate Kaggle submission was made.
- The fresh CLI top three are `Grinch's Ultimatum` **122,062**, `Victor Mercklé` **122,067**, and `wata` **122,179**; the verified gap is **2,720** instructions and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261212-wave20.json`, `evals/leaderboard-refresh-20261212T0620Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-12 08:00 UTC — frontier 124,773 and submission 59739228

- The wave21 listing refresh found 64 changed kernels and 18 changed datasets; 77 unique complete candidate files were audited. Six malformed or partial files were skipped and one invalid candidate row was rejected.
- Alex Chilton's refreshed Rudolph dataset supplied 9 strict exact-valid reductions: `scored_0034`, `scored_0076`, `scored_0080`, `scored_0172`, `scored_0261`, `scored_0513`, `scored_0621`, `scored_0968`, and `scored_0972`.
- Exact replay passed all 1,000 rows at **124,773**. Output SHA-256: `8274C663EF115600DC1FAEF5FA05CDCB451AAF0E62F68F2A9DEE362DC7507FF4`.
- Kaggle submission **59739228** returned **124,773**, matching local replay. The fresh CLI top three are `Grinch's Ultimatum` **122,054**, `Victor Mercklé` **122,059**, and `wata` **122,179**; the verified gap is **2,719** instructions and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261212-wave21.json`, `evals/leaderboard-refresh-20261212T0800Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-12 16:14 UTC — frontier 124,542 and submission 59761599

- The wave22 listing refresh found 22 changed kernels and 8 changed datasets; 29 unique complete candidate files were audited. Two malformed or partial files were skipped and no invalid candidate rows were accepted.
- Alex Chilton's refreshed Rudolph dataset supplied 154 strict exact-valid reductions over 124,773.
- Exact replay passed all 1,000 rows at **124,542**. Output SHA-256: `08BCE3F75048A14605D2EA7A88A6D81741B924411E26BFB2536F8C7A4E14DA04`.
- Kaggle submission **59761599** returned **124,542**, matching local replay. The fresh CLI top three are `Grinch's Ultimatum` **122,044**, `Victor Mercklé` **122,049**, and `wata` **122,139**; the verified gap is **2,698** instructions and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261212-wave22.json`, `evals/leaderboard-refresh-20261212T1614Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.

## 2026-12-13 08:18 UTC — frontier 124,502 and submission 59797237

- The wave23 listing refresh found 26 changed kernels and 7 changed datasets; 27 unique complete candidate files were audited. Two malformed or partial files were skipped and no invalid candidate rows were accepted.
- Alex Chilton's refreshed Rudolph dataset supplied 35 strict exact-valid reductions over 124,542.
- Exact replay passed all 1,000 rows at **124,502**. Output SHA-256: `00B2DD1F659C14580D25AA3C89CB775C073042BFC0B6966C116BD3B712DFE08`.
- Kaggle submission **59797237** returned **124,502**, matching local replay. The fresh CLI top three are `67` **121,200**, `灭建国` **121,778**, and `wata` **121,897**; the verified gap is **3,302** instructions and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261213-wave23.json`, `evals/leaderboard-refresh-20261213T0818Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.
## 2026-12-16 15:34 UTC — frontier 124,434 and submission 59971422

- Retried 15 selected public kernels; all 15 downloads completed and the audit found 15 unique complete candidate files.
- Dennis's portfolio supplied 9 strict exact-valid reductions over the 124,444 frontier. No invalid candidate rows were accepted.
- Exact replay passed all 1,000 rows at **124,434**. Output SHA-256: `E64804251D5D54C31AA797858B90A76274A9FF8567A74E8A1D59BB3520AA121A`.
- Kaggle submission **59971422** returned **124,434**, matching local replay.
- The current public top three are `67` **119,700**, `wata` **119,740**, and `KaizaburoChubachi` **120,300**. The verified gap is **4,734 instructions**; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261216-wave32.json`, `evals/leaderboard-refresh-20261216T1534Z.json`, and raw artifacts under ignored `work/refresh-20261208-live/`.
## 2026-12-17 06:16 UTC — frontier 124,428 and submission 59997096

- Refreshed Sefa, Ozertuu, Goodpjw, Evgen, Ishan, Georgy, Ghazaros, Colton, and Raunak artifacts. The first conservative audit checked 20 unique complete portfolios and found six strict exact-valid reductions over 124,434: `scored_0744` (260→259), `scored_0745` (164→163), `scored_0803` (112→111), `scored_0936` (136→135), `scored_0234` (169→168), and `scored_0606` (145→144).
- The expanded audit checked 66 unique complete portfolios. A separate row-wise bank sweep scanned 66,853 rows; it found zero additional strict updates, zero invalid shorter rows, and retained the same output.
- Exact replay passed all 1,000 rows at **124,428**. Output SHA-256: `10C73D6B535B0E3A3EB34D5EFD9B5B97E41C5CC9983DFDE4AC33E8F0EAAE472C`.
- HYPERWALK's 250-puzzle, 30-second-per-puzzle run was valid but supplied zero strict updates. The prior Triwalk run also supplied zero updates. No duplicate submission was made for either negative control.
- Kaggle submission **59997096** returned **124,428**, matching local replay. The latest CLI leaderboard has `wata` **119,639**, `67` **119,669**, and `KaizaburoChubachi` **120,300**; the verified gap is **4,789 instructions** and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261217-wave34.json`, `evals/leaderboard-refresh-20261217T0616Z.json`, `evals/current-baseline.json`, and raw artifacts under ignored `work/refresh-20261208-live/wave34/`.
## 2026-12-17 15:46 UTC — frontier 124,423 and submission 60017898

- The wave35 Ghazaros pool refresh supplied `scored_0680` (177→176), lowering 124,428 to 124,427. After the state and SOTA refreshes completed, Ghazaros supplied `scored_0040` (164→163) and `scored_0206` (145→143), while Ozertuu supplied `scored_0773` (39→38). The exact-valid frontier is now **124,423**.
- The expanded kernel audit checked 23 unique complete portfolios against 124,423 and found zero additional strict updates and zero invalid candidate rows.
- Exact replay passed all 1,000 rows. Output SHA-256: `25A66C73592DAE11E280CD1D6A40443EE2CAD75F2F54C8930A3DAAFD2D444B1D`.
- Kaggle submission **60017898** returned **124,423**, matching local replay. The latest CLI leaderboard has `wata` **119,579**, `67` **119,638**, and `KaizaburoChubachi` **120,300**; the verified gap is **4,844 instructions** and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261217-wave35.json`, `evals/leaderboard-refresh-20261217T1546Z.json`, `evals/current-baseline.json`, and raw artifacts under ignored `work/refresh-20261208-live/wave35/`.
## 2026-12-18 01:42 UTC — frontier 124,324 and submission 60036942

- The refreshed Ishan frontier dataset supplied **63 strict exact-valid reductions** over 124,423, lowering the total to **124,324**. The strongest examples include `scored_0045` (151→145), `scored_0055` (73→71), `scored_0059` (127→124), and `scored_0069` (262→260).
- The expanded kernel audit checked 14 unique complete portfolios against 124,324 and found zero additional strict updates or invalid candidate rows.
- Exact replay passed all 1,000 rows. Output SHA-256: `D1149F3018C77509728C0E1FB601B3D42674BB0BE979FDDEAAC9CE793112DD0E`.
- Kaggle submission **60036942** returned **124,324**, matching local replay. The latest CLI leaderboard has `wata` **119,533**, `67` **119,578**, and `KaizaburoChubachi` **120,300**; the verified gap is **4,791 instructions** and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave36.json`, `evals/leaderboard-refresh-20261218T0142Z.json`, `evals/current-baseline.json`, and raw artifacts under ignored `work/refresh-20261208-live/wave36/`.
## 2026-12-18 02:12 UTC — wave37 negative control

- The post-wave36 refresh checked four dataset portfolios, nine kernel portfolios, and a retried Ghazaros pool artifact against the exact-valid **124,324** frontier. All audits were valid, with zero strict updates and zero invalid candidate rows.
- A targeted HYPERWALK run over the 100 longest rows at 45 seconds per puzzle was valid but supplied zero strict improvements. Its output hash matched the frontier: `D1149F3018C77509728C0E1FB601B3D42674BB0BE979FDDEAAC9CE793112DD0E`.
- No Kaggle submission was made because the candidate portfolio was not better than submission **60036942**. Evidence: `evals/live-refresh-20261218-wave37.json` and raw artifacts under ignored `work/refresh-20261208-live/wave37/`.
## 2026-12-18 02:42 UTC — wave38 frontier 124,323 and submission 60039181

- The post-wave37 kernel refresh audited seven SHA-256-unique complete portfolios. Goodpjw's deep rebuild supplied one strict exact-valid reduction: `scored_0911` (75→74).
- Zero invalid shorter rows were accepted. Exact replay passed all 1,000 rows at **124,323**. Output SHA-256: `2FEFD5424542CE68ECC219294C7BDB0FD3674DBE8BFDE4E0BBC1F64249B607BD`.
- Kaggle submission **60039181** returned **124,323**, matching local replay. The latest CLI leaderboard has `wata` **119,533**, `67` **119,578**, and `KaizaburoChubachi` **120,300**; the verified gap is **4,790 instructions** and top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave38.json`, `evals/leaderboard-refresh-20261218T0246Z.json`, `evals/current-baseline.json`, and raw artifacts under ignored `work/refresh-20261218-live/wave38/`.
## 2026-12-18 04:20 UTC — wave43 Cosmorin audit and resubmission

- Wave42's Jtheyogi HyperWalk 100×60-second control replayed valid at **124,323** and supplied zero strict updates; evidence is `evals/live-refresh-20261218-wave42.json`.
- Decoded Cosmorin's embedded portfolio from the pulled Kaggle notebook and exact-replayed it against the official 1,000-puzzle file. The candidate was valid at **124,424**, so it supplied zero strict updates over the 124,323 frontier.
- The merged wave43 output was byte-identical to wave38 (`2FEFD542...B607BD`). Per the authorized policy, submitted the verified frontier as Kaggle **60042238**; status COMPLETE and public score **124,323**.
- Fresh Kaggle CLI leaderboard: `wata` **119,533**, `67` **119,578**, `KaizaburoChubachi` **120,300**. Verified gap: **4,790**; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave43.json`, `evals/leaderboard-refresh-20261218T0420Z.json`, and `evals/current-baseline.json`.
## 2026-12-18 04:55 UTC — wave44 frontier and submission 60043374

- The fresh public-kernel refresh supplied Ozertuu's `santa-2026-open-frontier-lb-124-322` and Banany's Triwalk portfolio. Ozertuu supplied `scored_0215` (151→150), lowering the exact-valid frontier from **124,323** to **124,322**; Banany supplied zero additional strict rows.
- Exact replay passed all 1,000 rows. Output SHA-256: `A016730BB67582DCEC2B6A4A962AD0E7C93B6D1F7BD22459C5DF7DE6398AFE1C`.
- Kaggle submission **60043374** returned **124,322**, matching local replay. Fresh CLI leaderboard: `wata` **119,533**, `67` **119,578**, `KaizaburoChubachi` **120,300**. Verified gap: **4,789**; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave44.json`, `evals/leaderboard-refresh-20261218T0455Z.json`, `evals/current-baseline.json`, and raw artifacts under ignored `work/refresh-20261218-live/wave44/`.
## 2026-12-18 05:17 UTC — wave45–46 negative controls

- Audited six fresh complete portfolios against the **124,322** frontier: Sefa/Jinusun/Omralinov in wave45 and ELDLABL0/Dariush/Ramprasad in wave46.
- Both passes were exact-valid across 1,000 puzzles, with zero invalid rows and **0 strict updates**. Outputs remained byte-identical to wave44; no duplicate submission was made.
- Evidence: `evals/live-refresh-20261218-wave45.json`, `evals/live-refresh-20261218-wave46.json`, and `evals/current-baseline.json`.

## 2026-12-18 05:32 UTC — wave47–48 negative controls

- Audited Boruikang and Ghazaros in wave47, then Ishan and Viktor in wave48, against the **124,322** frontier.
- All selected rows were valid on 1,000 puzzles; the three audits supplied **0 strict row updates** and preserved the wave44 hash `a016730bb67582dcec2b6a4a962ad0e7c93b6d1f7bd22459c5df7de6398afe1c`.
- Evidence: `evals/live-refresh-20261218-wave47.json`, `evals/live-refresh-20261218-wave47-ghazaros.json`, and `evals/live-refresh-20261218-wave48.json`.

## 2026-12-18 05:37 UTC — authorized frontier resubmission 60044813

- Submitted the verified best file `work/refresh-20261218-live/wave44/merged-wave44.csv` after the negative-control waves, as authorized by the user.
- Kaggle completed submission **60044813** with public score **124,322**, matching exact replay.
- Exact local replay remains **124,322** with hash `a016730bb67582dcec2b6a4a962ad0e7c93b6d1f7bd22459c5df7de6398afe1c`.

## 2026-12-18 06:10 UTC — wave49 frontier and submission 60045878

- Sefa's HYPERWALK Pollard-Rho portfolio supplied `scored_0476` (188→187), lowering the exact-valid frontier from **124,322** to **124,321**.
- Exact replay passed all 1,000 rows. Output SHA-256: `ebfea193cd0a34186854c176b801e92c49a4bd6215abd3b007bece6bb2ae155e`.
- Kaggle submission **60045878** completed at public score **124,321**, matching local replay.
- The fresh CLI leaderboard has `wata` at **119,533**, leaving a verified gap of **4,788** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave49.json` and `evals/leaderboard-refresh-20261218T0610Z.json`.

## 2026-12-18 12:49 UTC — wave50 frontier and submission 60062207

- Helloromiro's graph rewrite supplied `scored_0040` (163→162), `scored_0279` (244→243), and `scored_0708` (138→136), lowering the exact-valid frontier from **124,321** to **124,317**.
- Exact replay passed all 1,000 rows. Output SHA-256: `ebbec146c7a44564070acd712cb6fac555d77c3324f8aed7f6bf5c1f1d244269`.
- Kaggle submission **60062207** completed at public score **124,317**, matching local replay.
- The fresh CLI leaderboard has `wata` at **119,490**, leaving a verified gap of **4,827** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave50.json` and `evals/leaderboard-refresh-20261218T1249Z.json`.

## 2026-12-18 13:11 UTC — wave51 frontier and submission 60063052

- Boruikang's refreshed live-intel portfolio supplied `scored_0765` (170→169), lowering the exact-valid frontier from **124,317** to **124,316**.
- Exact replay passed all 1,000 rows. Output SHA-256: `393b2a15d50a88ddb428fd6867af35498afab9236e8e73e2c24a03803f715844`.
- Kaggle submission **60063052** completed at public score **124,316**, matching local replay.
- The fresh CLI leaderboard has `wata` at **119,490**, leaving a verified gap of **4,826** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave51.json` and `evals/leaderboard-refresh-20261218T1311Z.json`.

## 2026-12-18 13:53 UTC — waves52–54 negative controls

- Wave52 exact-audited six complete portfolios from Avazaku, Dariush, Hazard, Prvsiyan, and Yummyummy; wave53 checked six Sharad v161 forks. All accepted rows were valid and both waves supplied **0 strict updates** over 124,316.
- Wave54 ran `elfopt-latest.exe` on the 200 longest rows for 10 seconds per puzzle with eight workers. The output remained valid and byte-identical, with **0 strict updates**.
- No duplicate Kaggle submission was made. Evidence: `evals/live-refresh-20261218-wave52.json`, `evals/live-refresh-20261218-wave53.json`, and `evals/live-refresh-20261218-wave54.json`.

## 2026-12-18 14:21 UTC — wave56 frontier and submission 60065840

- Goodpjw's refreshed deep-rebuild portfolio supplied `scored_0359` (102→101), lowering the exact-valid frontier from **124,316** to **124,315**.
- Exact replay passed all 1,000 rows. Output SHA-256: `79ea79dfb3de0ad9d2c00d00fdd945427fd2b208c30a1d962e132cf5aae4251d`.
- Kaggle submission **60065840** completed at public score **124,315**, matching local replay.
- The fresh CLI leaderboard has `wata` at **119,490**, leaving a verified gap of **4,825** instructions; top 1 remains unreached.
- Evidence: `evals/live-refresh-20261218-wave56.json` and `evals/leaderboard-refresh-20261218T1421Z.json`.

## 2026-12-18 15:16 UTC — wave57 negative control

- Exact-audited five complete outputs from Boruikang, Ghazaros, Prvsiyan, and Dennis against **124,315**.
- All selected rows were valid; the audit supplied **0 strict updates** and preserved the wave56 hash. No duplicate Kaggle submission was made.
- Evidence: `evals/live-refresh-20261218-wave57.json` and `evals/current-baseline.json`.

## 2026-12-18 15:36 UTC — authorized best-frontier resubmission 60068894

- Replayed `work/refresh-20261218-live/wave56/merged-wave56.csv` exactly: **1,000/1,000 valid**, **124,315 instructions**, SHA-256 `79ea79dfb3de0ad9d2c00d00fdd945427fd2b208c30a1d962e132cf5aae4251d`.
- Submitted the verified best file as Kaggle **60068894**; CLI status is **COMPLETE** with public score **124,315**, matching local replay. This is an authorized resubmission of **60065840**.
- The 15:51 UTC CLI leaderboard snapshot has `wata` first at **119,490** and `67` second at **119,500**; the verified gap remains **4,825** instructions.
- Evidence: `evals/submission-60068894.json`, `evals/leaderboard-refresh-20261218T1551Z.json`, and `evals/current-baseline.json`.

## 2026-12-18 16:43 UTC — wave58 X-Ray negative control

- Downloaded the new `lucifer19/santa-2026-the-elf-calculator-x-ray` kernel and audited 27 SHA-256-unique exact candidate files.
- All accepted rows were valid; the audit supplied **0 strict updates**, and the merged output stayed byte-identical to the 124,315 frontier. Three files with non-matching candidate IDs were skipped.
- No duplicate Kaggle submission was made because submission **60068894** already contains this exact frontier.
- Evidence: `evals/live-refresh-20261218-wave58.json` and `evals/current-baseline.json`.

## 2026-12-18 21:17 UTC — submission 60079412

Resubmitted the verified best 124,309 frontier after exact replay. Kaggle marked
submission **60079412** COMPLETE at public score **124,309**, matching local
replay; it duplicates **60077980** by authorization. Evidence:
`evals/submission-60079412.json`.

## 2026-12-18 23:43 UTC — waves72–74 negative controls and submission 60082414

- Waves72–74 exact-audited 27, 6, and 5 unique candidate portfolios from the refreshed public kernels and datasets. Every accepted row was valid; all three waves supplied **0 strict updates** over the 124,309 frontier.
- The best file was replayed exactly across **1,000/1,000 puzzles** at **124,309 instructions**, with SHA-256 `7eea050f072034af11e39696434bfb3fca389d784864bd3034803e74f2f64b1b`.
- Per the user's authorized duplicate-submit policy, the verified best file was submitted as Kaggle **60082414**. Kaggle marked it **COMPLETE** at public score **124,309**, matching local replay; it duplicates **60081036**.
- The current CLI top 1 is `wata` at **119,490**, leaving a verified gap of **4,819** instructions. Top 1 remains unreached.
- Evidence: `evals/live-refresh-20261219-wave72-final.json`, `evals/live-refresh-20261219-wave73.json`, `evals/live-refresh-20261219-wave74.json`, `evals/replay-20261219-best.json`, `evals/submission-60082414.json`, and `evals/leaderboard-refresh-20261218T2342Z.json`.


## 2026-12-19 13:45 UTC — Wave87 frontier and submission 60115948

- Ozertuu's Open Frontier kernel supplied one exact-valid row improvement: `scored_0350` 50→48. Three unique candidates were audited; no invalid or skipped rows.
- Exact replay passed 1,000/1,000 puzzles at **124,204** instructions; output SHA-256 `2a2edcfcf23239b270bc0e7d1d4afc8f514d8441bb7ba823fa23f13b8de39ef0`.
- Kaggle submission **60115948** is COMPLETE at public score **124,204**, matching local replay.
- `wata` remains first at **119,490**, leaving a **4,714-instruction** gap. Top 1 remains unreached.
- Evidence: `evals/live-refresh-20261219-wave87.json`, `evals/submission-60115948.json`, and `evals/leaderboard-refresh-20261219T1346Z.json`.

## 2026-12-19 16:08 UTC — Wave89 exact-search negative control and submission 60122305

- The refreshed public CSV audit and Ghazaros pool scan added **0** strict rows. Mikhail's CP-SAT solver also added **0** rows across all 199 feasible-list IDs; broader searches of `scored_0604` and `scored_0274` did not improve their incumbent lengths.
- Exact replay passed all 1,000 puzzles at **124,203**; the output remained byte-identical with SHA-256 `6ade98a8393b0a1e6937446bd4716c0473d0faeb39933bc2d4a30bd5e8e48d69`.
- The authorized best file was submitted as Kaggle **60122305**. Kaggle marked it COMPLETE at **124,203**, matching local replay.
- `wata` remains first at **119,490**, leaving a **4,713-instruction** gap. Top 1 is not reached.
- Evidence: `evals/live-refresh-20261219-wave89.json`, the Wave89 CP-SAT reports, `evals/submission-60122305.json`, and `evals/leaderboard-refresh-20261219T1618Z.json`.

## 2026-12-19 17:16 UTC — Wave90 frontier and submission 60124820

- The Wave90 public artifact audit accepted two strict Ghazaros rows: `scored_0400` (210→208) and `scored_0677` (211→210). The exact-valid frontier fell from **124,203** to **124,200**.
- Exact replay passed all 1,000 puzzles; output SHA-256: `53da31bc46e8a578d0c25ff30b0a3a51ec4284b61714507d890302869439fee1`.
- Kaggle submission **60124820** completed at public score **124,200**. A subsequent Ghazaros/Ishan dataset refresh found zero further updates.
- Evidence: `evals/live-refresh-20261219-wave90.json`, `evals/live-refresh-20261219-wave90-late.json`, and `evals/submission-60124820.json`.

## 2026-12-19 17:29 UTC — Wave91 frontier and submission 60125259

- Goodpjw's new gap-guided kernel supplied one strict exact-valid row: `scored_0658` (158→157), lowering the frontier from **124,200** to **124,199**.
- Exact replay passed all 1,000 puzzles; output SHA-256: `0e0a39c780c469288363c73372529a2a5f141476337c5efe9694790d3af7afc8`.
- Kaggle submission **60125259** completed at **124,199**, matching the staged CSV and local replay.
- The fresh leaderboard snapshot still places `wata` at **119,490**; gap **4,709**, top 1 not reached.
- Evidence: `evals/live-refresh-20261219-wave91.json`, `evals/replay-20261219-wave91.json`, `evals/submission-60125259.json`, and `evals/leaderboard-refresh-20261219T1736Z.json`.

## 2026-12-19 18:00 UTC — Wave92 public refresh; no score change

- Eighteen unique refreshed public artifacts produced no strict row updates; the exact-valid frontier remained 124,199 with the Wave91 SHA-256.
- The titled 124,197 kernel did not provide a 124,197 submission artifact. No duplicate submission was made in this pass.
- Evidence: `evals/live-refresh-20261219-wave92.json` and `logs/2026-12-19-wave92.md`.

## 2026-12-19 18:34 UTC — Wave93 refresh, constructor pilot, and final submission 60127383

- Four unique refreshed public portfolios yielded no strict updates. A separate MIT C++ constructor pilot generated 80 valid programs for the longest rows but shortened none; the pilot averaged 10.35 instructions per target.
- Exact replay passed all 1,000 puzzles at 124,199, SHA-256 `0e0a39c780c469288363c73372529a2a5f141476337c5efe9694790d3af7afc8`. The best was first submitted as 60126808 after the audit, then finally resubmitted as 60127383 after the constructor pilot, per user request; both completed at the same score.
- The latest CLI leader remains wata at 119,490; the gap is 4,709. Top 1 is not reached.
- Evidence: the Wave93 audit, constructor pilot, replay, final submission 60127383, and 18:34 UTC leaderboard JSON records.

## 2026-12-21 — Waves124–126 negative controls

- Wave124's four public kernel portfolios supplied zero strict rows; the 250-puzzle native candidate replayed valid at 124,241 and did not improve 124,165.
- Wave125 tested four shared-value synthesis modes on a 64-puzzle hard panel; all were valid and found zero strict updates.
- Wave126's public breaker LNS panel had 37 Windows worker errors and zero strict updates; its merged output remained valid at 124,165.
- Evidence: `evals/wave124-public-audit.json`, `evals/wave124-native-search.json`, `evals/wave125-shared-synthesis-panel.json`, and `evals/wave126-breaker-panel.json`.

## 2026-12-21 13:43 UTC — Wave127 frontier and submission 60221630

- Five public strict rows lowered the exact-valid frontier from 124,165 to **124,160**. Cosmorin supplied three, Ozertuu's kernel one, and Ozertuu's refreshed dataset one.
- Fourteen later public CSVs and the native LNS hard panel supplied no further update. Exact replay passed all 1,000 puzzles at 124,160; the output hash is recorded in `evals/replay-20261221-wave127.json`.
- Kaggle submission **60221630** completed at 124,160, matching local replay. `wata` remains first at 119,366; the gap is 4,794 and top 1 is not reached.
- The documented README command (`PYTHONPATH=src`; `python -m unittest discover -s tests -v`) passed all 22 standard-library tests.
- Evidence: Wave127 audit, replay, submission, and leaderboard records under `evals/`.

# 2026-12-21 15:18 UTC — Wave129 best submission 60226030

- Refreshed public Kaggle kernels and datasets after Wave128. The 20 unique complete CSVs supplied one strict row improvement: `scored_0708` 135→134 from Goodpjw's DAG-LNS programs. No invalid candidate rows were accepted.
- Scanned Ghazaros's public pool: 23,721 programs, zero shorter valid rows. Triwalk's two 64-puzzle hard-panel passes each ran 16 seconds per puzzle and found zero strict updates.
- Exact replay passed all 1,000 puzzles at **124,156**, SHA-256 `065d5ba0abf41c1c0141447dda096786bfa35bc9a4d781cb861c73342b9f1ce0`.
- Kaggle submission **60226030** is COMPLETE at **124,156**, matching local replay.
- Fresh 15:18 UTC Kaggle leaderboard: `wata` at **119,366**; gap **4,790**, so 4,791 further savings are needed to pass. Top 1 is not reached.
- All 22 standard-library tests passed. Prize eligibility for reused public sequences remains unresolved.
- Evidence: Wave128/129 audits, Triwalk, replay, submission, and leaderboard records under `evals/`.

# 2026-12-21 15:38 UTC — Wave130 best submission 60226915

- Fresh public Kaggle artifacts supplied one strict row improvement: `scored_0839` 159→158 from Alex Chilton's refreshed Rudolph programs. Fourteen unique complete CSVs were audited with zero invalid rows.
- A focused 30-second Triwalk run on the changed row found no further strict update.
- Exact replay passed all 1,000 puzzles at **124,155**, SHA-256 `e8adb89a6b492dfcdc1bd1555d2ec8aec90d8221eff4475a110dd3f8aa23ba4b`.
- Kaggle submission **60226915** is COMPLETE at **124,155**, matching local replay.
- Fresh 15:38 UTC Kaggle leaderboard: `wata` at **119,366**; gap **4,789**, so 4,790 further savings are needed to pass. Top 1 is not reached.
- Prize eligibility for reused public sequences remains unresolved.
- Evidence: Wave130 public audit, Triwalk report, replay, submission, and leaderboard records under `evals/`.

# 2026-12-21 15:48 UTC — Wave131 refreshed public candidates; no score change

- Six SHA-256-unique complete CSVs from refreshed Kaggle kernels and datasets were audited against 124,155. All rows were valid; there were zero strict updates. The rebuilt output remained byte-identical to Wave130.
- The new Ishank dataset listing returned HTTP 404 on download, so its refreshed artifact was unavailable for this pass.
- Kaggle submission **60226915** remains COMPLETE at **124,155**.
- Fresh leaderboard check: `wata` at **119,366**; gap **4,789**, with **4,790** more instructions required to pass. Top 1 remains unreached.
- Evidence: Wave131 public audit, summary, submission status, and leaderboard records under `evals/`.

## 2026-12-21 16:31 UTC — Wave132 public refresh and exact peephole search; no score change

- Audited 24 unique complete public portfolios and 16 recent Kaggle kernel outputs against 124,155; there were zero invalid rows and zero strict updates.
- Scanned 2,956 rows in Georgy's duplicate-ID program bank. The exact compactor shortened 21 bank candidates, but none beat the current row frontier.
- Tested exact dead-code removal, duplicate live-value forwarding, and two-to-one live-register rewrites on the frontier and nine alternate public portfolios. All runs replayed valid and none shortened a portfolio.
- Full replay passed all 1,000 puzzles at **124,155**, SHA-256 `e8adb89a6b492dfcdc1bd1555d2ec8aec90d8221eff4475a110dd3f8aa23ba4b`. Kaggle resubmission **60228918** is COMPLETE at the same score.
- Fresh 16:31 UTC leaderboard: `wata` at **119,366**; gap **4,789**, with **4,790** further instructions needed to pass. Top 1 remains unreached.
- Evidence: `evals/wave132-summary.json` and the Wave132 audit, replay, submission, and leaderboard records.

## 2026-12-21 16:43 UTC — Leaderboard refresh; frontier unchanged

- Kaggle CLI now places `Isaiah @ Tufa Labs` first at **119,119**. The verified local and submitted frontier remains **124,155**, a **5,036** gap; 5,037 further savings are needed to pass.
- Submission **60228918** remains the latest completed best submission. No duplicate was needed because the frontier hash and score are unchanged.
- Top 1 remains unreached. Evidence: `evals/leaderboard-refresh-20261221T1643Z.json` and `evals/submission-60228918.json`.

## 2026-12-21 17:23 UTC — Submission and leaderboard confirmation

- Kaggle still lists submission **60228918** as the latest completed submission at **124,155**.
- The leader remains `Isaiah @ Tufa Labs` at **119,119**; the **5,036** gap is unchanged. Top 1 remains unreached.
- Evidence: `evals/leaderboard-refresh-20261221T1723Z.json` and `evals/submission-60228918.json`.

## 2027-01-01 — Waves254–258 and submission 60808431

- Wave254 reran on current frontier hash `ae36d598…`, scanning 3,087 cuts on
  40 long rows. It found 1,478 helpers and tested 1,379 two-step plus 1,112
  three-step extensions, with no strict update.
- Wave255's retained-tail search used earlier equal-score input hash
  `53a1d3d…`; its 40 searches and 19,760 transitions found no target-covering
  route on that input. The current-frontier rerun stopped without a report.
- Wave256 searched current public artifacts and discussion-reported row IDs;
  it found no eligible new program-bearing candidate. Ambiguous `Other`-term
  source output was excluded.
- Wave257's full target-directed beam also used earlier equal-score input hash
  `53a1d3d…`; it searched 997 rows, 5,894 cut states, and 160,538 helper
  transitions in 248.439 seconds with no strict update. Its merged output
  retained current frontier hash `ae36d598…`, and the 1,000-row replay stayed
  valid at 123,518.
- Wave258's dynamic two-layer helper pilot carried concrete 48-register states
  and target masks across five non-overlapping rows. It ran 180.664 seconds,
  hit row caps on three rows, and found zero goal states or strict updates.
- A fresh public-kernel audit exact-replayed Borui's output at 123,907 with no
  strict row gains. Alex Chilton's running allocator kernel repeated methods
  already audited here and had no explicit code license.
- The authorized best frontier was submitted as Kaggle **60808431** and
  completed at **123,518**, matching exact replay. Cong Lu remains first at
  **117,976**; 5,543 savings are needed to pass.
- Evidence: `evals/wave254-summary.json` through
  `evals/wave258-state-search.json`, `evals/wave258-public-kernel-audit.json`,
  `evals/submission-60808431.json`, and
  `evals/leaderboard-refresh-20270101T0939Z.json`.

## 2027-01-01 10:54 UTC — Wave259 compact suffix search and submission 60812628

- An exact three-operation enumeration on the only cut-four row with at most
  16 live registers (`scored_0892`) found no way to reach its remaining target
  from the seven live values. One- and two-operation reachability were also
  absent; 74 unique first-step outputs and 6,853 second-step states were
  checked.
- Nonlinear QF_BV probes grew in memory and were stopped before returning a
  solver result. No result from those probes is counted as proof.
- The current frontier replayed valid across 1,000 puzzles at **123,518**;
  its hash stayed `ae36d598…`. Per user policy, Kaggle submission **60812628**
  is COMPLETE at **123,518**.
- Cong Lu remains first at **117,976**. The gap is **5,542** and 5,543
  savings are needed to pass.
- Evidence: `evals/wave259-summary.json`,
  `evals/submission-60812628.json`, and
  `evals/leaderboard-refresh-20270101T1054Z.json`.
