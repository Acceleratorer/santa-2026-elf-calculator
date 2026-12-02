# Milestone — Parameterized harvest audit

**Date:** 2026-12-02 16:17 UTC

`tools/harvest_audit.py` now accepts `--frontier`, repeated `--root`,
`--output`, and `--report` arguments and records puzzle/frontier hashes.

The CLI replayed 133 SHA-256-unique complete portfolios from the latest
submission harvest and OpPrime refresh against the exact-valid 125,251
frontier. The result stayed exact-valid at **125,251**, with **0 strict row
updates** and **0 invalid shorter rows**. The rebuilt output hash is identical
to the frontier: `835f19f2ba1317c8ddf75d29062e2f40c29429778d5a7249be3cb5f3f19ef0e6`.

Evidence: [`evals/harvest-20261202T2257Z.json`](../evals/harvest-20261202T2257Z.json).
