# Milestone — Atakan v16 practice-first scored holdout

**Date:** 2026-12-03

Atakan Aldemir v16 `elf_multiplier_frontier` was tested with the practice-first gate. The full 200-puzzle practice replay produced 72 strict exact-valid row reductions and saved 117 instructions (32,649 → 32,532). A 20-puzzle hard probe confirmed one strict saving; style 11, style 13, coalition style 12, and four alternate salts did not add savings.

The scored 1,000-puzzle replay was exact-valid at 125,233 and byte-identical to the current parent. No submission was made. The live Kaggle CLI snapshot showed `ghostmaxxx` at 122,988, so the verified local gap was 2,245 instructions and top 1 was not reached.

Evidence: [evals/atakan-v16-practice-scored-20261204.json](../evals/atakan-v16-practice-scored-20261204.json).
