# Optimizer directions

## Current state — 2026-12-22 (Wave138)

- Exact-valid frontier: **124,125**; Kaggle submission **60284027** is COMPLETE at the same score. Full replay passed all 1,000 puzzles; SHA-256 is `3c1536c3eb885be1e23107c31462d62a515b7c05e68b06d07faca230caeb11c2`.
- Wave138 exact-audited 21 unique portfolios (18 new outputs plus three prior controls) and accepted nine valid one-instruction reductions from Alex Chilton's register allocator.
- The 16:06 UTC Kaggle CLI snapshot has `Isaiah @ Tufa Labs` first at **119,119**, leaving **5,006** instructions between the local frontier and first place. At least **5,007** more must be saved to pass; top 1 is not reached.
- The 15-row Sidhaarth seedbank/LNS pilot completed three configurations in 1,067.9 seconds with zero strict updates; its full replay remained byte-identical at its 124,134 input. Wave139 is testing a different constructor with register-pressure-aware compilation. Preserve source attribution if public candidates are used.
- Kaggle discussion [766518](https://www.kaggle.com/competitions/santa-2026/discussion/766518) leaves prize eligibility for reused public instruction sequences unresolved. Preserve source attribution and make no eligibility claim.
- Evidence: `evals/wave138-summary.json`, `evals/wave138-public-kernel-audit.json`, `evals/wave138-seedbank-lns-pilot.json`, `evals/replay-20261222-wave138.json`, `evals/submission-60284027.json`, and `evals/leaderboard-refresh-20261222T1603Z.json`.

### Next work

1. Continue the Wave139 standalone allocator and fresh-public-output audits; validate every accepted row against 124,125 and replay the full portfolio before submission.
2. Prioritize a structurally different value-generation or cross-target synthesis method, including target-group sharing and register-pressure-aware scheduling. Use a held-out hard panel before scaling.
3. Require new run timestamps or program bytes before repeating public audits.
4. Refresh the live leaderboard before each submission decision. Keep exact replay over all 1,000 puzzles as the submission gate.

## Previous state — 2026-12-21 (Wave122)

Wave122 lowered the exact-valid frontier from 124,175 to 124,165 with ten one-instruction row reductions. Submission 60206002 completed at 124,165; see the Wave122 audit, replay, and submission records below.

## Previous state — 2026-12-20 (Waves108–112)

- Exact-valid frontier: **124,175** across all 1,000 puzzles; Kaggle submission **60171795** is COMPLETE at the same score.
- Public leader: wata at **119,366**, leaving a **4,809** gap; 4,810 instructions must be removed to pass.
- Wave108's register-pressure output supplied two strict rows and three total instructions of savings. Waves109–112 found no more complete-portfolio improvements. Wave111 also row-audited 34 partial Lucifer patches (2,826 rows), with no shorter rows. Wave112's two full candidates from Ishank and Alex were valid and did not improve the frontier.
- Alex Chilton's register allocator kernel uses backward two-step dictionary search and farthest-next-use register allocation. Its latest run's own solver totaled 1,479,926 instructions; the merged and polished public portfolio stayed at 124,175. Treat these as reusable construction ideas, not as a better artifact.
- The Waves108–112 output hash is 5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f.
- Evidence: evals/live-refresh-20261220-wave108.json through evals/live-refresh-20261220-wave112.json, evals/lucifer-partial-audit-20261220-wave111.json, evals/replay-20261220-wave112.json, evals/submission-60171795.json, and evals/leaderboard-refresh-20261220T1507Z.json.

### Next work

1. Search a structurally different value-DAG construction basin with explicit cross-target reuse; repeated public portfolio merges have plateaued at 124,175.
2. Use a held-out hard panel before scaling. The gap requires 4,810 instructions of savings, so prioritize methods that can improve many rows rather than another small refresh.
3. Exact-replay all 1,000 puzzles before submission. Preserve source attribution; Kaggle discussion 766518 raised prize-eligibility questions about reusing public instruction sequences, and eligibility is not settled here.

## Previous state — 2026-12-20 (Wave105)

- Exact-valid frontier: **124,178** across all 1,000 puzzles; Kaggle submission **60159598** is COMPLETE at the same score.
- Public leader: `wata` at **119,366**, leaving a **4,812** gap. Top 1 is not reached.
- Wave105 audited two unique portfolios from the refreshed Ishank dataset and a new GPU Pollard-Rho kernel; neither supplied a strict row update. The latest exact replay matches SHA-256 `22e367975d261c096b89e45652a310561642984b1b79ed7873d798aece8a5590`.
- Evidence: `evals/live-refresh-20261220-wave105.json`, `evals/replay-20261220-wave105.json`, `evals/submission-60159598.json`, and `evals/leaderboard-refresh-20261220T0930Z.json`.

### Next work

1. Explore a different value-generation basin with explicit cross-target reuse; repeated portfolio merges and incumbent-only search have saturated.
2. Use a held-out hard panel before scaling, then exact-replay all 1,000 puzzles and submit only a valid frontier.
3. Preserve source attribution. Kaggle discussion 766518 raised prize-eligibility questions about reusing public instruction sequences; do not describe eligibility as settled.

## Previous state — 2026-12-19 (Wave89)

- Verified local frontier: **124,203** instructions across all 1,000 scored puzzles; Kaggle submission `60122305` is COMPLETE at the same score.
- Public leader: `wata` at **119,490**, leaving a **4,713-instruction** gap. Top 1 is not reached.
- Wave89 found no strict updates across eight complete public CSVs, 23,721 Ghazaros pool programs, or 199 Mikhail feasible-list puzzles. The bounded CP-SAT outputs all have the same SHA-256 as the frontier.
- `scored_0604` stayed at 104 instructions after the 3,706-value, two-layer 600-second search; `scored_0274` stayed at 129 after the two-layer 240-second search. Increasing the same bounded hub universe did not expose a better program.
- Evidence: `evals/live-refresh-20261219-wave89.json`, `evals/ghazaros-pool-audit-20261219-wave89.json`, all `evals/mikhail-*-wave89*.json` reports, `evals/submission-60122305.json`, and `evals/leaderboard-refresh-20261219T1618Z.json`.

## Previous state — 2026-12-19 (Wave88)

- Verified local frontier: **124,203** instructions across all 1,000 scored puzzles; Kaggle submission `60117862` is COMPLETE at the same score.
- Public leader: `wata` at **119,490**, leaving a **4,713-instruction** gap. Top 1 is not reached.
- Wave88's 23-artifact audit shortened `scored_0694` from 140 to 139. The HyperWalk artifact and separate Georgy bank row scan supplied no additional strict reduction.
- Avoid replaying the same public pool: candidate paths and hashes are in `evals/live-refresh-20261219-wave88-all.json`; submission and leaderboard status are in `evals/submission-60117862.json` and `evals/leaderboard-refresh-20261219T1444Z.json`.

## Earlier findings from public sources

Georgy Mamarin's [Public Frontier Tracker](https://www.kaggle.com/datasets/georgymamarin/santa-2026-two-program-lineages) includes puzzle headroom, source lineage, frontier history, and a CP-SAT study of two public lineages. In its 232-puzzle sample, 228 programs already match the lower bound for splices of those two lineages; only four cases remain open: scored_0493, scored_0331, scored_0781, and scored_0847. A repeated splice search is unlikely to help those 228 cases unless it introduces a new intermediate value.

The tracker ranks puzzles by gap_to_trivial_bound, the difference between the current program length and the number of targets not already present in the starting registers. This is remaining theoretical headroom, not predicted savings. Its largest-headroom examples include scored_0051, scored_0183, scored_0218, scored_0729, and scored_0744.

The refreshed [Goodpjw optimizer dataset](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs) contains several distinct C++ stages beyond portfolio merging: window search, target-block rebuilding, shared synthesis, interface closure/relay, and global scheduling. The 02:03 UTC refresh added seven byte-new complete artifacts and supplied 1,263 strict instructions of savings across 345 puzzles; the Alex, Ozertuu, and Suyongan 125,303 portfolios agree on the new frontier family. A Windows-safe native runner tested Goodpjw's `elfopt.cpp` and `triwalk.cpp` on the 100 longest programs for 12 seconds per puzzle without a strict gain; retain these as negative controls. The earlier 00:10 live probe checked the direct submission pool and Yusuke pool without improvement. Earlier pilots also tested value-walk, ruin-and-recreate, joint recipes, suffix rebuild, target-branch pruning, and a small CP-SAT probe.

## Next work

1. Prioritize genuinely new construction lineages, portfolio sources, or synthesis methods; repeated bounded CP-SAT over the same incumbent/hub values produced no reduction across the full 199-ID feasible list.
2. Refresh residual-headroom and register-pressure rankings, then target a different search basin rather than increasing the same hub cap again.
3. Keep a practice or held-out validation gate for new strategies, then exact-replay all 1,000 scored puzzles before submission.
4. Keep local exact and Kaggle public scores separate in the record. The top score observed in this refresh is **119,490**; the local frontier is **4,713** instructions above it.

## Reproducibility

Historical optimizer pilots and their limits are recorded below and in
`evals/README.md` and `logs/experiment-log.md`. The latest candidate hashes,
frontier, exact evaluation, submission, and leaderboard are pinned in
`evals/live-refresh-20261219-wave89.json`,
`evals/mikhail-cpsat-wave89.json`,
`evals/submission-60122305.json`,
`evals/leaderboard-refresh-20261219T1618Z.json`, and
`evals/current-baseline.json`. Raw downloads and generated CSVs stay under
ignored `work/`.

- Historical public-input manifest: `evals/public-audit-inputs.json`.
- Historical no-op candidate probe: evals/live-probe-2026-11-30T0010Z.json.
- Historical optimizer pilots: evals/README.md and logs/experiment-log.md.
- Competition resources: [data](https://www.kaggle.com/competitions/santa-2026/data), [code](https://www.kaggle.com/competitions/santa-2026/code), [models](https://www.kaggle.com/competitions/santa-2026/models), and [discussion](https://www.kaggle.com/competitions/santa-2026/discussion).\n
