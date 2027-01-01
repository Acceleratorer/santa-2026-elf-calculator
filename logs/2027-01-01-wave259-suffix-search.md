# Wave259 — bounded suffix search

The current exact-valid frontier stayed at **123,518**. The only cut-four row
with at most 16 live registers was `scored_0892`: its remaining target 789,432
could not be reached in one or two operations, and an exact three-operation
enumeration over all seven live values found no completion. The enumeration
covered 74 unique first-step outputs and 6,853 second-step states in 0.256 s.

QF_BV probes on `scored_0218` and `scored_0892` were stopped before a solver
answer as memory grew. They produced no candidate and are not counted as
negative proofs. The incumbent was replayed across all 1,000 puzzles and
submission **60812628** completed at **123,518**. Cong Lu remains first at
**117,976**, leaving a **5,542-instruction gap**; 5,543 savings are needed to
pass.

Evidence: [Wave259 evaluation](../evals/wave259-summary.json),
[submission record](../evals/submission-60812628.json),
[leaderboard snapshot](../evals/leaderboard-refresh-20270101T1054Z.json), and
the scratch enumerator under `work/wave259-smt/`.
