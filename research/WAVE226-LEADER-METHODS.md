# Wave226 — public leader methods and next search

## Leader artifacts

The latest Kaggle CLI snapshot on 2026-12-31 showed Cong Lu at 118,087,
Isaiah @ Tufa Labs at 118,088, and Gnomes Alone in third at 118,917. Searches
for the public handles `congluml` and `pressman1`, plus score-keyword kernel
and dataset searches, found no public top-1 solver or downloadable portfolio.
Kaggle lists Cong Lu's public submission `60665089` at 118,087, but the
submission download returned 403 Forbidden. No private-access workaround was
attempted. The verified public frontier available locally remained 123,521.

The Kaggle model search returned two public complexity/difficulty predictors
([Elf Difficulty Model](https://www.kaggle.com/models/sanstvqx/elf-difficulty-model)
and [Complexity Predictor](https://www.kaggle.com/models/sefacicek46/santa-2026-elf-calculator-complexity-predictor)),
not solver weights or program portfolios.

## Value-set fusion

Akib Shaikh's [Merge + Value Fusion notebook](https://www.kaggle.com/code/akibshaikh07/santa-2026-lb-123521-merge-value-fusion)
describes combining value sets from several candidate DAGs, then searching
rewires, helper replacements, and bridge values before pruning. This changes
the available intermediate-value set, unlike the Wave226 two-step target-form
scan or another incumbent-only backward-beam pass. Its published score is
123,521, so the value is in its alternative DAG lineages as search seeds.

The Wave226 probe is an independent implementation using the high-level idea;
it does not copy notebook code. On the 50 longest rows, 34 public portfolios
supplied 161 exact-valid alternatives with 44 novel intermediate-value sets.
The resulting seed was four instructions longer than the frontier. A 60-second
per-row Triwalk pass found no strict update, and the full merged replay stayed
byte-identical to the baseline. A separate 60-second reheat of the three
Wave223 public movers also found no update. Evidence is in
[`evals/wave226-value-fusion.json`](../evals/wave226-value-fusion.json),
[`evals/wave226-value-fusion-seed-selection.json`](../evals/wave226-value-fusion-seed-selection.json),
[`evals/wave226-fresh-mover-seeds.json`](../evals/wave226-fresh-mover-seeds.json),
and [`evals/wave226-fresh-movers.json`](../evals/wave226-fresh-movers.json).

A wider pass scanned the other 947 rows against the same 34 portfolios. It
validated 2,649 alternatives, skipped 29,548 duplicate program byte strings,
and found novel-value lineages on 369 rows. Triwalk searched the 50 highest-
novelty rows for 30 seconds each with four workers; none improved the frontier.
The selected seed was 162 instructions longer. See
[`evals/wave226-value-fusion-wide.json`](../evals/wave226-value-fusion-wide.json)
and its linked seed and audit reports.

## Other late public sources

- Ghazaros Barseghyan's [Error-Chunk Merge notebook](https://www.kaggle.com/code/ghazarosbarseghyan91/santa-2026-error-chunk-merge)
  and updated [program-pool dataset](https://www.kaggle.com/datasets/ghazarosbarseghyan91/santa-2026-program-pool)
  provide a diversified program bank and adaptive targeting. The completed
  pool audit found no strict update; use any new value lineage only as a seed.
- Tony Montana's [Winning Meta-Port notebook](https://www.kaggle.com/code/tonymonyte/santa-2026-the-elf-calculator-winning-meta-port)
  overlaps the existing rebuild and LNS probes, so it has lower priority.
- Borui's [Live Intel kernel](https://www.kaggle.com/code/boruikang/santa-2026-live-intel-frontier-lb-123-907)
  is leaderboard telemetry rather than a solver.
- Zikuanqi's [123,769 walkthrough](https://www.kaggle.com/code/zikuanqi/santa-2026-latest-solution-123769-walkthrough)
  emitted a complete valid portfolio but no row beat the 123,521 frontier.
  S00u7a's [verified lab](https://www.kaggle.com/code/s00u7a/how-to-hit-123-573-public-verified-lab)
  produced a run log without a complete `id,program` CSV.

Kaggle's pulled notebook metadata exposed no code license for the Akib,
Ghazaros, or Meta-Port sources. Their source code stays out of this repository;
public candidate programs are tracked separately with provenance and exact
validation.

## Discussion signals

Recent discussion reports reinforce that small local edits on a saturated
frontier often return zero, while a fresh row improvement can make a targeted
reheat more valuable. One independent report describes zero wins from local
rebuilds and near-finished-program walks; another recommends allocating time
to the longest programs before small local fixes. These are community
observations, not verified results for this portfolio:
[five measured local searches](https://www.kaggle.com/competitions/santa-2026/discussion/774997),
[December search plateau](https://www.kaggle.com/competitions/santa-2026/discussion/774018),
and [where new cuts still come from](https://www.kaggle.com/competitions/santa-2026/discussion/773799).
