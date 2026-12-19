## Current checkpoint — 2026-12-19 11:19 UTC

- Verified frontier: **124,208**; Kaggle submission `60109844` is COMPLETE and matches exact replay.
- The refreshed Goodpjw gap-guided portfolio supplied `scored_0206` at 139 instructions. A later Sefa, Ozertuu, and Dennis refresh supplied no further strict row.
- A 15-puzzle complexity-model-guided native pass over wave78's high-residual rows found no gain; see `evals/model-guided-wave78-negative.json`.
- Top 1 is **119,490**, leaving a **4,718-instruction** gap. Continue with new value-DAG construction lineages and stronger synthesis states.
- Wave81 checked six unique portfolios across three passes, including completed Ghazaros and Viktor kernels; no strict improvements, invalid rows, or skipped files were found. The verified best frontier was resubmitted. See `evals/live-refresh-20261219-wave81-summary.json`.


## 2026-12-03 12:46 UTC — new research gate

- Four fresh complete public portfolios exact-audited against 125,230: **0 strict updates**, 0 invalid rows, output hash unchanged.
- Alexahern benchmark v5.1 adds a stronger counting bound (32,768), closes the named 6–8 tail class under its measured scope, and leaves register pressure as the actionable search frontier.
- Concrete target: `scored_0129` has a valid 255-value set but the best known schedule needs 49 registers; a 48-register schedule would save one instruction. Treat this as an open, bounded probe rather than a claim of infeasibility.
- Do not submit until a register-aware candidate is exact-valid across all 1,000 rows.

## Latest checkpoint — 2026-12-03 12:30 UTC

- Verified local frontier: **125,230 instructions** over all 1,000 scored puzzles.
- Goodpjw Triwalk supplied `scored_0558` at 104 instructions, improving 105→104.
- Kaggle submission **59301760** returned 125,230 and matched independent replay.
- The public leader is 122,651; the local gap is 2,579. Top 1 remains unreached.
- Continue only with new lineage bytes or a materially different synthesis state; the current repeated public pool has already been audited.

# Optimizer directions

## Current state

- Verified local frontier: 125,231 instructions over all 1,000 scored puzzles.
- Best public leaderboard score at the latest 2026-12-03 12:01 UTC check: 122,651; local gap: 2,580.
- Kaggle submission `59296190` returned 125,231. The local replay score and submission score are both recorded separately.
- The exact public pool is pinned in evals/public-audit-inputs.json. Raw source files stay under ignored data/raw.

## What the latest sources say

Georgy Mamarin's [Public Frontier Tracker](https://www.kaggle.com/datasets/georgymamarin/santa-2026-two-program-lineages) includes puzzle headroom, source lineage, frontier history, and a CP-SAT study of two public lineages. In its 232-puzzle sample, 228 programs already match the lower bound for splices of those two lineages; only four cases remain open: scored_0493, scored_0331, scored_0781, and scored_0847. A repeated splice search is unlikely to help those 228 cases unless it introduces a new intermediate value.

The tracker ranks puzzles by gap_to_trivial_bound, the difference between the current program length and the number of targets not already present in the starting registers. This is remaining theoretical headroom, not predicted savings. Its largest-headroom examples include scored_0051, scored_0183, scored_0218, scored_0729, and scored_0744.

The refreshed [Goodpjw optimizer dataset](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs) contains several distinct C++ stages beyond portfolio merging: window search, target-block rebuilding, shared synthesis, interface closure/relay, and global scheduling. The 02:03 UTC refresh added seven byte-new complete artifacts and supplied 1,263 strict instructions of savings across 345 puzzles; the Alex, Ozertuu, and Suyongan 125,303 portfolios agree on the new frontier family. A Windows-safe native runner tested Goodpjw's `elfopt.cpp` and `triwalk.cpp` on the 100 longest programs for 12 seconds per puzzle without a strict gain; retain these as negative controls. The earlier 00:10 live probe checked the direct submission pool and Yusuke pool without improvement. Earlier pilots also tested value-walk, ruin-and-recreate, joint recipes, suffix rebuild, target-branch pruning, and a small CP-SAT probe.

## Next work

1. Use the latest dataset row lineage to target the three changed rows and the highest-headroom puzzles; keep the native 100-puzzle runs as negative controls.
2. Test the four open lineage cases separately. Keep the two-lineage CP-SAT bound as a stop condition for cases where it already equals the current frontier.
3. For the other high-headroom puzzles, search for genuinely new shared intermediate values or a better target order; do not treat the theoretical headroom as an expected gain.
4. Promote only strict, validator-confirmed savings from practice to a scored holdout, then rebuild and replay the full 1,000-puzzle portfolio.
5. Refresh the public pool and leaderboard before every new submission. Require a verified local result below the current public score; record the Kaggle submission score separately.

## Reproducibility

The late 2026-12-03 refresh checked new Ishan, Avazaku, and Alex artifacts with
zero strict row updates. Asterios `elf_pair` tied the longest practice puzzle
and timed out on a wider bounded probe. The post-merge pool replay also found
zero strict updates against 125,231. Continue only with new lineage bytes or a
materially different synthesis state.

- Latest input hashes, sources, and exact build output: evals/public-audit-inputs.json.
- Latest frontier and leaderboard comparison: evals/leaderboard-refresh-20261203T1201Z.json and evals/current-baseline.json.
- Latest no-op candidate probe: evals/live-probe-2026-11-30T0010Z.json.
- Historical optimizer pilots: evals/README.md and logs/experiment-log.md.
- Competition resources: [data](https://www.kaggle.com/competitions/santa-2026/data), [code](https://www.kaggle.com/competitions/santa-2026/code), [models](https://www.kaggle.com/competitions/santa-2026/models), and [discussion](https://www.kaggle.com/competitions/santa-2026/discussion).\n
