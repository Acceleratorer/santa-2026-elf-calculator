# 2026-12-20 — Wave112: candidate audit and next search

## Result

The exact-valid frontier remains **124,175** instructions across 1,000 puzzles. Kaggle's CLI snapshot at 2026-12-20 15:07 UTC reports `wata` at **119,366**, a **4,809**-instruction gap; 4,810 further removals are needed to pass. Submission **60171795** is COMPLETE at 124,175 and matches local exact replay. The official metric minimizes the sum of instructions, and the competition has no public/private split ([evaluation rules](https://www.kaggle.com/competitions/santa-2026/overview/evaluation)).

## Candidate evidence

- **Alex Chilton's Rudolph allocator:** the newly published `submission.csv` was audited against the 124,175 frontier. It had zero invalid rows and zero strict row updates; merging it left the frontier byte-identical. Its log describes a backward two-step dictionary, a farthest-next-use register allocator, and a polish pass, but its own solver plus polish did not improve the portfolio in this refresh ([notebook](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator); details are included in the [combined Wave112 audit](../evals/live-refresh-20261220-wave112.json)). Candidate SHA-256: `466c11bbd0c5ebe3f04d095ad430f09ff95fa159175fbc7c472dbbc477d5da60`.
- **Ishank's refreshed frontier dataset:** its latest `submission.csv` was audited with zero invalid rows and zero strict updates, so it also left the frontier unchanged ([dataset](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs); details are included in the [combined Wave112 audit](../evals/live-refresh-20261220-wave112.json)). Candidate SHA-256: `ef19a72cd0e48a45a912289c5e5d21797170ff9dcab6a6a9618841a6e1bfe8d0`.
- The combined two-candidate audit found zero invalid rows and zero strict updates. Exact replay of the resulting 1,000-program CSV passed at 124,175 with SHA-256 `5aec2d9945234264d90935afb7ac759aaa5b031aa2e0a03def46814245d4ab0f` ([combined audit](../evals/live-refresh-20261220-wave112.json), [replay](../evals/replay-20261220-wave112.json)). The byte-identical best frontier was resubmitted as **60171795**, which completed at the same score ([submission record](../evals/submission-60171795.json), [leaderboard snapshot](../evals/leaderboard-refresh-20261220T1507Z.json)).

## Search direction

In the comments on [Ehan Mallick's compute-versus-algorithm discussion](https://www.kaggle.com/competitions/santa-2026/discussion/763764), Hillside Collective recommends exploring structurally different seeds and register-pressure fixes. This is useful as a hypothesis, not evidence that either approach will improve this frontier. The repeated null merges above support testing a new construction basin before spending more time polishing the same programs.

### Next experiment: shared-hub construction with orthogonal seeds

1. Select a fixed, held-out panel of 64 difficult puzzles using current program length and shared-value count; freeze the panel and all random seeds before the run. Keep a separate 16-puzzle validation slice out of tuning.
2. Generate four seed portfolios with matched compute budgets. Vary both target order and the candidate shared helpers: include multiplicative hubs (integer factors or quotients among targets) and additive hubs (small exact offsets around target multiples). Reject any helper that violates the puzzle's value limit.
3. For each seed, jointly choose recipes for small target groups so the search can pay for a helper once and reuse it across targets. Compile under the 48-register constraint, then run the same existing polisher on every seed. Record raw score, polished score, peak register pressure, and DAG overlap with the incumbent.
4. Compare each arm to the incumbent and to an equal-budget repeated-seed control. Continue only if the held-out slice improves and the validation slice confirms a strict gain. Then apply that arm to the full 1,000 puzzles, keep only row-level strict improvements that pass exact replay, and submit only if the validated total beats 124,175.

This experiment tests whether construction diversity plus cross-target reuse can escape the current local-search plateau. A positive held-out result is the gate; the discussion post alone is not.

## Local records

- `evals/live-refresh-20261220-wave112.json`
- `evals/replay-20261220-wave112.json`
- `evals/leaderboard-refresh-20261220T1507Z.json`
- `evals/submission-60171795.json`
- `evals/leaderboard-refresh-20261220T1507Z.json`
