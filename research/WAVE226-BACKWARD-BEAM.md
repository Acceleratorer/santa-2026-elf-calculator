# Wave226 — backward-beam search

Wave226 tested the public [`ZQ051031/kaggle-santa-2026`](https://github.com/ZQ051031/kaggle-santa-2026) solver at pinned commit `0b8ce7863d0464a0d57780198850dda66f6edd8a` (Apache-2.0). It builds target programs with a backward beam, varied target order and toolkit seeds, then validates generated portfolios with the exact simulator.

The search covered all baseline ranks 21–1,000 in five logged bands: 980 jobs in 1,360.0 seconds. The separate top-20 candidate artifact was also audited over all 1,000 puzzles; it was byte-identical to the frontier, though its audit has no per-job solver log. No band produced a strict row improvement. Every candidate passed full validation and replayed at 123,521 with the frontier SHA-256 `dd92205e307ac095e2b88e9955733d9513c4bb6b0e89157cb54b9ebc332cb2ea`.

The full metrics are in [`evals/wave226-backward-beam.json`](../evals/wave226-backward-beam.json). Raw candidates, logs, and per-band audits remain under ignored `work/wave226-backward-solver/`.

This closes another incumbent-seeded backward search on the current public frontier. The next useful search should change the available intermediate-value set, not only extend the same target-directed beam.
