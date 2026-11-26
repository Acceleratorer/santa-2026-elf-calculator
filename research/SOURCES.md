# Research sources

Checked 2026-11-26 16:41 UTC. Public pages and local API downloads can change; record the retrieval time and exact replay score with each experiment.

## Competition and data

- [Santa 2026 — The Elf Calculator](https://www.kaggle.com/competitions/santa-2026): competition overview, data, rules, discussions, and leaderboard.
- [Kaggle API documentation](https://www.kaggle.com/docs/api): official command-line/API entry point.
- [Santa 2026 Elf Calculator: Programs + Experiments](https://www.kaggle.com/datasets/asteriospanoras/santa-2026-elf-programs-and-experiments), Apache-2.0. Its 2026-11-26 16:23 UTC `best_programs.csv` replays to 127,713; the dataset itself is not committed.
- [Ozertuu — Multi-Engine Frontier, 127,692](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-692). Latest checked run: 2026-11-26 16:27 UTC; its output replays to 127,692.
- [Ishan Karnick — Frontier Programs, 127,734](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-734). Output replays to 127,734.
- The current 127,692 merge uses 988 Asterios rows and 12 Ozertuu rows. An audit of all 17 downloaded kernel outputs and four Asterios dataset snapshots found no lower total. See `evals/current-baseline.json` for exact input hashes and source counts.

## Local notebooks retained for research

These files were present in the working folder and are moved into `research/notebooks/`. They rely on Kaggle-mounted inputs, are not part of the package runtime, and stay local rather than being redistributed in Git. Follow the license shown on each Kaggle page before sharing notebook material.

- [Santa 2026 | Multi-Engine Frontier](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-796)
- [Santa is Back: a Gift per Run](https://www.kaggle.com/code/asteriospanoras/santa-2026-santa-is-back-a-gift-per-run)
- [Santa 2026 | Frontier Programs](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-798)
- [Elf Calc | Live Range Compactor](https://www.kaggle.com/code/avazaku/elf-calc-live-range-compactor)

Candidate CSVs from public notebook outputs are treated as untrusted inputs and independently replayed by `elfcalc` before use.

## Optimizer sources tested locally

- [Ross Wade — Santa 2026 Elf Calculator, Proved](https://www.kaggle.com/datasets/rosswade/santa-2026-elf-calculator-proved), CC0-1.0. Its `setwalk.cpp`, `sa.cpp`, `santa.hpp`, and `search.hpp` were downloaded to the ignored `data/raw/optimizers/ross/` folder for a bounded search pilot.
- [goodpjw2008 — Santa 2026 DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), Apache-2.0. Its `triwalk.cpp` was downloaded to the ignored `data/raw/optimizers/triwalk/` folder.
- [Atakan — Joint Recipes for Large Puzzles](https://www.kaggle.com/code/atakanaldemir/santa-2026-joint-recipes-for-large-puzzles) motivated the complementary value-set search pilot. No third-party optimizer source is committed.
