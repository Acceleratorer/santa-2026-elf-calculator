# Wave148 — next basin after LNS plateau

- **Frontier:** 123,872 instructions, exact-valid on 1,000 puzzles
- **Search result:** seven independent Wave148 searches, zero strict updates
- **Best submission:** Kaggle 60337216, COMPLETE at 123,872
- **Next basin:** target-specific synthesis plus register-pressure-aware construction

Repeated cut/regrow and value-set annealing have not moved the frontier. The
next experiment should use a held-out hard panel and build target cones from
scratch while accounting for the 48-register schedule, then replay all 1,000
puzzles before any submission.
