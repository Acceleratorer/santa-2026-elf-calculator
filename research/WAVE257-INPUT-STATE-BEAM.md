# Wave257 — target-directed input-state beam

## Question

Can a bounded search from a live register state find newly constructed helper
values that shorten a target tail, without restricting helpers to values from
the incumbent tail or the mixed-radix donor bank?

## Method and result

At selected target-write cuts, the beam enumerated arithmetic helper values
from currently available register values. A helper entered the beam only when
it enabled at least one missing target. Target closure, register assignment,
the 48-register rule, and exact row validation were checked before promotion.

The full pass selected all 1,000 puzzles from the earlier equal-score input
with SHA-256 `53a1d3d7731f0db318d6c6129ca9c97e64422f24d4e366bc39030cef4a16bbb9`.
It searched 997, skipped three rows with fewer than two target writes,
evaluated 5,894 cut states, and expanded 160,538 helper transitions. It took
248.439 seconds and found zero strict row updates on that input. The merged
portfolio retained the current frontier hash and exact-replayed valid at
**123,518**. This does not close the current-frontier target-directed helper
gate; a rerun on the current hash is still needed before drawing that
conclusion.

## Related experiments and next direction

- Wave254's rerun searched incumbent-cut preimages and one/two/three-operation
  helpers from current frontier hash `ae36d598…`.
- Wave255 searched retained incumbent-tail value sets.
- Waves252–253 tested independent mixed-radix donor programs and
  cost-aware helper selection; none had positive net savings.
- Wave256 found no eligible public program artifact for three discussion rows
  or the current leader. The exact-source findings are in
  [`evals/wave256-public-delta.json`](../evals/wave256-public-delta.json).

The remaining promising direction needs a different search state or new
program-bearing source data: a joint circuit search that can retain multiple
non-target intermediates based on downstream target-set value, rather than
requiring an immediate target unlock. It needs a small held-out panel and a
register-feasible exact replay gate before any broad run.

## Sources

- [Santa 2026 competition data](https://www.kaggle.com/competitions/santa-2026/data)
- [Santa 2026 public code](https://www.kaggle.com/competitions/santa-2026/code)
- [Discussion 767579](https://www.kaggle.com/competitions/santa-2026/discussion/767579), which reports alternative programs for several rows but no retrievable artifact was found for this refresh.
- [Synthetic exact-optima dataset](https://www.kaggle.com/datasets/labring/santa-2026-35420-puzzles-with-exact-optima), CC BY 4.0; used for search inspiration only in Wave255.
- [Current leaderboard snapshot](../evals/leaderboard-refresh-20270101T0902Z.json)

Raw candidates and beam logs remain under ignored `work/wave257-input-beam/`.
