# Wave149 — synthesis after CP-SAT plateau

- **Frontier:** 123,872 instructions, exact-valid on 1,000 puzzles
- **CP-SAT result:** 32-row free-DAG and 8-row cross-recipe passes, zero strict updates
- **Best submission:** Kaggle 60337216, COMPLETE at 123,872
- **Next basin:** generate target cones from scratch with register pressure in the objective

Public recipe recombination has now been exhausted on the longest rows. Keep
the exact replay gate and explore new intermediate values or target-specific
construction rather than another pool merge.
