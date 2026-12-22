# 2026-12-22 — Wave139 frontier research

## Fresh public outputs

Since the 15:46 UTC Wave138 snapshot, Kaggle surfaced two new kernel runs and two relevant dataset updates. The two complete portfolio CSVs exact-audited against 124,125 were valid, but neither contained a strict row improvement. Alex Chilton's allocator rerun reported a 124,125 merged score and zero polish savings. The audit is in [`evals/wave139-public-kernel-audit.json`](../evals/wave139-public-kernel-audit.json).

## Standalone allocator pilot

The pilot used a copied version of Alex Chilton's `polish.cpp`/`rudolph.cpp` route: rebuild the value DAG, ruin and recreate per-target and paired-target regions, then compile with farthest-next-use register scheduling. On Windows, the copied allocator's `long`/`1L << 40` sentinel was not portable because `long` is 32-bit; the ignored copy was corrected to `long long`/`1LL` before compiling. The smoke row was valid but unchanged. The 15-row hard panel ran the public two-round/two-pair settings; all candidates were exact-valid, none was shorter, and the full portfolio replayed valid at 124,125 with the baseline hash unchanged. Runtime was 302.976 seconds. See [`evals/wave139-register-polish-pilot.json`](../evals/wave139-register-polish-pilot.json).

## Leader trace and next direction

The live CLI leader is `Isaiah @ Tufa Labs`, team 17399636, at 119,119. Its latest public submission is 60229076. Kaggle returned 403 when its CSV was requested, and searches found no reproducible Santa 2026 solver or dataset for the leader. See [`evals/wave139-leader-trace.json`](../evals/wave139-leader-trace.json).

The community [discussion 766739](https://www.kaggle.com/competitions/santa-2026/discussion/766739) reports that longer LNS, public-value CP-SAT recombination, and large portfolio merges did not improve the public frontier. The remaining suggested direction is to select different intermediate values. Wave139's register polish also found no gain, so the next local run should change the constructed value set, not repeat incumbent-only polish or the completed seedbank settings.
