# 2026-12-22 — Wave138 frontier research

## Public portfolio audit

The refresh pulled recent solver-relevant Kaggle outputs and exact-audited 21 unique complete portfolios against the 124,134 frontier: 18 new candidate outputs plus three prior controls. Alex Chilton's [Rudolph the Red-Nosed Register Allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) supplied nine valid one-instruction reductions, lowering the exact-valid frontier to **124,125**. The title of Katsudonchan's kernel suggested 124,114, but its output contained no submission CSV; its log only replayed inputs at 124,129 and 124,132. Do not use notebook titles as score evidence.

Full replay passed at SHA-256 `3c1536c3eb885be1e23107c31462d62a515b7c05e68b06d07faca230caeb11c2`. Kaggle submission **60284027** completed at 124,125. At the 16:06 UTC CLI snapshot, the leader remained at 119,119; 5,007 additional savings are needed to pass.

Evidence: [`evals/wave138-public-kernel-audit.json`](../evals/wave138-public-kernel-audit.json), [`evals/wave138-seedbank-lns-pilot.json`](../evals/wave138-seedbank-lns-pilot.json), [`evals/replay-20261222-wave138.json`](../evals/replay-20261222-wave138.json), [`evals/submission-60284027.json`](../evals/submission-60284027.json), and [`evals/leaderboard-refresh-20261222T1603Z.json`](../evals/leaderboard-refresh-20261222T1603Z.json).

## Fresh-trajectory experiment

The public [Sidhaarth Shree synthesizer kernel](https://www.kaggle.com/code/sidhaarthshree/santa-2026-built-from-scratch-synthesizer) exposes a warm-start seedbank mode with configurable LNS and allocation-climb settings. Wave138 resumed it with deterministic, separately checkpointed five-row ranges over the prepared hard panel. All 15 rows were exact-valid, but three configurations and 24 LNS iterations each produced no strict updates over 1,067.9 seconds. The full merged portfolio replayed at 124,134 with the baseline SHA-256, so there was nothing to rebase onto 124,125. The full result is recorded in [`evals/wave138-seedbank-lns-pilot.json`](../evals/wave138-seedbank-lns-pilot.json); repeating the same basin and parameters is not recommended.

## Frontier direction

The community discussion [Santa 2026 discussion 766739](https://www.kaggle.com/competitions/santa-2026/discussion/766739) reports that longer LNS, public-value CP-SAT recombination, and large portfolio merges did not beat the frontier. It points to selecting different intermediate values as an open direction; it does not provide a reproducible winning solver. Wave139 tests a standalone allocator polish route, then records whether it finds anything beyond 124,125.
