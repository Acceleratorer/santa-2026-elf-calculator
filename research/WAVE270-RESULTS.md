# Waves270–271 — new parent graphs and alternate starts

## Verified frontier

The exact-valid frontier remains **123,231** across all 1,000 puzzles. Kaggle
submission **60867296** is COMPLETE. At 14:37 UTC, Cong Lu leads with **117,976**;
the gap is 5,255, so at least **5,256** additional savings are needed to pass.

## Wave270: multiparent value-DAG search

The source audit covered 850 Wave261-cleared IDs outside the previous target
cohort. Of these, 238 had at least one distinct source-verified parent graph:
119 had two distinct parents and 119 had three. The search tested 16 seeds for
each of two target-root objectives and included same-lineage controls.

No row improved. The output is byte-identical to the frontier, with the same
SHA-256 `7a10cff354e4700a8399fe0a28d356f7833739124576c4a22d02ae80945a8605`.
The report separates the final portfolio delta (0) from the raw rejected
row-search delta (-1).

Five fresh public portfolios, including a new cut-and-regrow run, also exact
replayed without a shorter frontier row. See the
[multiparent evaluation](../evals/wave270-multiparent.json),
[public refresh](../evals/wave270-public-refresh.json), and
[cut-and-regrow audit](../evals/wave270-cut-regrow-audit.json).

## Wave271: matched alternate-start reheat

[Li Youyi’s public 17-puzzle follow-up](https://www.kaggle.com/code/liyouyi/santa-2026-did-we-pick-the-right-17-puzzles)
flagged alternate starts with substantially lower peak register use. The
row-level audit selected four exact alternatives from Alex Chilton’s
[CC0-1.0 v1062 dataset](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs/versions/1062).
The current rows were either exact matches to Alex v1090 (also CC0-1.0) or
Apache-attributed Ozertuu rows with matching credit records.

Matched-seed Triwalk runs tested seeds 0–15 on each current and alternate
start, with a 24-second budget and the same native settings. All 128 runs
finished; no row shortened. The alternate with the largest peak drop,
`scored_0384` (peak 42 to 33), did not open a better basin under this engine.
The other rows (`0353`, `0408`, `0860`) each had a two-register peak drop and
also produced no update. Two other candidates from the public picker were held
out: `scored_0290` came from a dataset version labeled `other`, and
`scored_0853` had no row-level lineage record in its merged dataset artifact.

See the [Wave271 evaluation](../evals/wave271-alternate-seeds.json) and
[14:37 UTC leaderboard snapshot](../evals/leaderboard-refresh-20270102T1437Z.json).

## Next search direction

Repeated local rewrites and fixed-parent unions have now saturated these
verified rows. New experiments should prioritize a genuinely different shared
middle-value layer or fresh source-cleared frontier deltas. The public
[GoodPJW gap-guided report](https://www.kaggle.com/code/goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-123-231)
reports much lower improvement rates on converged starts than on fresh ones;
[Omralinov’s search analysis](https://www.kaggle.com/code/omralinovtllama/santa-2026-how-programs-get-shorter-lb-123-231)
also found that most historical gains came from changing shared value layers,
while local neighborhoods stalled on converged rows. Top 1 remains unreached.
