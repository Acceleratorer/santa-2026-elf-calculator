# 2026-12-22 — Wave134: Top 1 gap and current public search

## Current gap

At **04:11 UTC**, Kaggle's CLI showed `Isaiah @ Tufa Labs` first at
**119,119**. The locally verified Wave134 portfolio is **124,139**, so the
gap is **5,020** instructions and **5,021** more must be saved to pass.
Kaggle scores the sum across all 1,000 valid programs, with lower better and
no public/private split ([evaluation rules](https://www.kaggle.com/competitions/santa-2026/overview/evaluation),
[leaderboard](https://www.kaggle.com/competitions/santa-2026/leaderboard)).

## Latest public methods

Kaggle's CLI kernel listing through 03:42 UTC showed these latest claims:

- **124,139:** [Ozertuu open frontier](https://www.kaggle.com/code/ozertuu/santa-2026-open-frontier-lb-124-139),
  [Sefa beam dictionary](https://www.kaggle.com/code/sefacicek46/santa-2026-beam-dict-open-frontier-lb-124-139),
  [Sefa HYPERWALK/Pollard-Rho](https://www.kaggle.com/code/sefacicek46/santa-2026-hyperwalk-pollard-rho-lb-124-139),
  [Omralinov's 20 dead ends](https://www.kaggle.com/code/omralinovtllama/santa-2026-20-dead-ends-measured-lb-124-139),
  and [Goodpjw's gap-guided GPU rebuild](https://www.kaggle.com/code/goodpjw2008/santa-2026-gap-guided-gpu-rebuild-lb-124-139).
- **124,140:** [Gamerd's Triwalk live annealing](https://www.kaggle.com/code/gamerdsinghvi/santa-2026-triwalk-live-annealing-lb-124-140).
- New related work includes [Avazaku's register-pressure search](https://www.kaggle.com/code/avazaku/elf-calc-register-pressure-search)
  and [Hrushikesh's 280-idea notebook](https://www.kaggle.com/code/hrushikeshpawar/santa-2026-280-ideas-one-by-one).

The six exact-valid row improvements that moved our portfolio from 124,145 to
124,139 came from Alex Rudolph (`scored_0098`, `0154`, `0299`, `0829`, `0898`)
and Goodpjw DAG-LNS (`scored_0224`). Full replay passed all 1,000 puzzles and
Kaggle submission 60254003 completed at 124,139. Evidence is in
`evals/wave134-public-audit.json`, `evals/replay-20261222-wave134.json`, and
`evals/submission-60254003.json`. The local exact peephole compactor found no
additional reductions. Two native cut-regrow passes over 120 and 160 longest
rows found no updates; a 1,000-row, 30-second-per-row pass is now running.

The 124,139 result closes only six points of the current 5,020-point gap.

## Research implications

In the comments on [Ehan Mallick's compute-and-algorithm discussion](https://www.kaggle.com/competitions/santa-2026/discussion/763764),
Hillside Collective argues that repeatedly annealing the same starting
skeleton plateaus. The comment recommends cold/high-headroom puzzles,
structurally different seeds, and register-pressure repair; it reports that
breaking a shared dependency hub can sometimes remove 4–8 instructions at
once. Treat these as
hypotheses to test, not guaranteed gains.

Name searches for team 17399636 / `Isaiah @ Tufa Labs`, `119119`, `Isaiah`, and
the possible Kaggle handle `pressman1` found no public Santa notebook or
dataset from the leader. This search is not proof that no unindexed or newly
published artifact exists. A separate Orbit Wars leaderboard uses the same
team label, so identity links across competitions remain unconfirmed.

## Next search directions

1. Exact-audit fresh outputs from the 124,139 notebooks and the newest
   `englishpatient/santa-2026-per-puzzle-lengths` dataset; keep score claims
   separate from row-level replay results.
2. Use residual headroom, DAG overlap, shared-hub centrality, and peak register
   pressure to choose a small hard panel. Search different value-DAG seeds and
   target-group sharing before spending a larger budget on the incumbent's
   local neighborhood.
3. Run scheduling/rematerialization searches on candidate DAGs that exceed the
   48-register bound, and compare against equal-budget incumbent-only anneals.
4. Recheck public kernels and the leaderboard on each wave. Submit only a
   complete exact-valid portfolio that is at least as good as the current
   verified best.

The official [code page](https://www.kaggle.com/competitions/santa-2026/code)
and [discussion page](https://www.kaggle.com/competitions/santa-2026/discussion)
are the source for newly shared kernels and method claims.
