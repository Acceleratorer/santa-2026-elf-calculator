# Optimizer directions

## Current state

- Verified local frontier: 127,189 instructions over all 1,000 scored puzzles.
- Best public leaderboard score at the 2026-11-27 21:09 UTC check: 123,983; local gap: 3,206.
- No Kaggle submission has been made. The local replay score is not a Kaggle submission score.
- The exact public pool is pinned in evals/public-audit-inputs.json. Raw source files stay under ignored data/raw.

## What the latest sources say

Georgy Mamarin's [Public Frontier Tracker](https://www.kaggle.com/datasets/georgymamarin/santa-2026-two-program-lineages) includes puzzle headroom, source lineage, frontier history, and a CP-SAT study of two public lineages. In its 232-puzzle sample, 228 programs already match the lower bound for splices of those two lineages; only four cases remain open: scored_0493, scored_0331, scored_0781, and scored_0847. A repeated splice search is unlikely to help those 228 cases unless it introduces a new intermediate value.

The tracker ranks puzzles by gap_to_trivial_bound, the difference between the current program length and the number of targets not already present in the starting registers. This is remaining theoretical headroom, not predicted savings. Its largest-headroom examples include scored_0051, scored_0183, scored_0218, scored_0729, and scored_0744.

The refreshed [Goodpjw optimizer dataset](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs) contains several distinct C++ stages beyond portfolio merging: window search, target-block rebuilding, shared synthesis, interface closure/relay, and global scheduling. Sargis Khachatryan live-range compactor output replayed at 127,295 and shortened the preceding 127,296 merge by one instruction. Goodpjw subsequent 127,294 output lowered the merged frontier by another instruction, for 16 total savings versus the earlier 127,310 checkpoint. The later Ozertuu 127,290 output lowered it by four more instructions. Goodpjw's 127,240 output lowered it by another 23 instructions. The new block-rebuild pilot found no strict savings on 20 high-headroom practice puzzles at one second per puzzle; the shared-synthesis pilot found none on three puzzles and produced longer candidates. Earlier pilots also tested value-walk, ruin-and-recreate, joint recipes, suffix rebuild, target-branch pruning, and a small CP-SAT probe.

## Next work

1. Explore different search states and seeds for target-block and triwalk optimization on practice puzzles. Keep the negative pilots as controls and record the seed, source hash, runtime, and exact replay for each run.
2. Test the four open lineage cases separately. Keep the two-lineage CP-SAT bound as a stop condition for cases where it already equals the current frontier.
3. For the other high-headroom puzzles, search for genuinely new shared intermediate values or a better target order; do not treat the theoretical headroom as an expected gain.
4. Promote only strict, validator-confirmed savings from practice to a scored holdout, then rebuild and replay the full 1,000-puzzle portfolio.
5. Refresh the public pool and leaderboard before any submission. Require a verified local result below the current public score; record a Kaggle submission score separately.

## Reproducibility

- Latest input hashes, sources, and exact build output: evals/public-audit-inputs.json.
- Latest frontier and leaderboard comparison: evals/frontier-refresh-2026-11-27T2109Z.json.
- Historical optimizer pilots: evals/README.md and logs/experiment-log.md.
- Competition resources: [data](https://www.kaggle.com/competitions/santa-2026/data), [code](https://www.kaggle.com/competitions/santa-2026/code), [models](https://www.kaggle.com/competitions/santa-2026/models), and [discussion](https://www.kaggle.com/competitions/santa-2026/discussion).
