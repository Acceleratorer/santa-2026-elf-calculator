# Milestone — X-Ray and fresh-kernel harvest

**Date:** 2026-12-02 16:34 UTC

The X-Ray dataset (`lucifer19/elf-calculator-x-ray-programs`) and fresh outputs
from Mahdi, W14, and Rahul were audited against the exact-valid 125,251 frontier.
The audit retained 14 SHA-256-unique complete `id,program` portfolios after
excluding partial patch/bank files and non-portfolio exports.

All selected rows were exact-valid. There were **0 strict row updates**, **0
invalid shorter rows**, and the rebuilt output stayed byte-identical to the
frontier at **125,251 instructions**. No duplicate Kaggle submission was made.

Evidence: [`evals/harvest-20261202-new.json`](../evals/harvest-20261202-new.json).
