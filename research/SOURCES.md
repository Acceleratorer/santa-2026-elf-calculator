# Research sources

Checked 2026-11-26. Public pages and local API downloads can change; record the version and total score with each experiment.

## Competition and data

- [Santa 2026 — The Elf Calculator](https://www.kaggle.com/competitions/santa-2026): competition overview, data, rules, discussions, and leaderboard.
- [Kaggle API documentation](https://www.kaggle.com/docs/api): official command-line/API entry point.
- [Santa 2026 Elf Calculator: Programs + Experiments](https://www.kaggle.com/datasets/asteriospanoras/santa-2026-elf-programs-and-experiments), Apache-2.0. Downloaded locally for the 127,796-instruction portfolio; the dataset itself is not committed.

## Local notebooks retained for research

These files were present in the working folder and are moved into `research/notebooks/`. They rely on Kaggle-mounted inputs, are not part of the package runtime, and stay local rather than being redistributed in Git. Follow the license shown on each Kaggle page before sharing notebook material.

- [Santa 2026 | Multi-Engine Frontier](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-796)
- [Santa is Back: a Gift per Run](https://www.kaggle.com/code/asteriospanoras/santa-2026-santa-is-back-a-gift-per-run)
- [Santa 2026 | Frontier Programs](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-798)
- [Elf Calc | Live Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor)

Candidate CSVs from public notebook outputs are treated as untrusted inputs and independently replayed by `elfcalc` before use.
