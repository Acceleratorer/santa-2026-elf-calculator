# Milestone — Post-125233 rerun negative control

**Date:** 2026-12-02 20:04 UTC

The latest Rudolph rerun plus refreshed Ishan and Hillside artifacts were
replayed against the exact-valid 125,233 frontier. Four complete portfolios
were deduplicated; all selected rows were valid and **0 strict row updates**
were found.

The rebuilt output stayed byte-identical at 125,233 instructions with hash
`588ad434036f951d687fe01cbecd6fa6b293ce026d104584dd902e07c719720d`. No
duplicate Kaggle submission was made.

Evidence: [`evals/harvest-20261203-rerun-wave.json`](../evals/harvest-20261203-rerun-wave.json).
