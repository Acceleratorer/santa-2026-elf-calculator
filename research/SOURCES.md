# Research sources

Last checked 2026-11-27 10:56 UTC. Kaggle pages and public artifacts change frequently; current retrieval times, exact replay scores, and hashes are in evals/current-baseline.json.

## Competition pages and data

- [Santa 2026 competition overview](https://www.kaggle.com/competitions/santa-2026)
- [Official competition data](https://www.kaggle.com/competitions/santa-2026/data)
- [Official competition code](https://www.kaggle.com/competitions/santa-2026/code)
- [Official competition models](https://www.kaggle.com/competitions/santa-2026/models)
- [Official competition discussion](https://www.kaggle.com/competitions/santa-2026/discussion)
- [Kaggle API documentation](https://www.kaggle.com/docs/api)

## Latest public candidates checked

Viktor Barbarich’s 2026-11-27 10:45 UTC output replays to 127,334 instructions. The exact merge of that output and the audited public pool also replays to 127,334. Ozertuu’s 10:40 UTC output replays to 127,335. The best live leaderboard submission was 124,099 at the recorded snapshot. Individual candidate scores and hashes are in evals/current-baseline.json.

- Earlier snapshot: [Ozertuu — Multi-Engine Frontier, 127,644](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-644). The Kaggle CLI reported an unknown license when this version was retrieved; its portfolio remains local and is not redistributed here.
- [Ozertuu — Verified Programs dataset](https://www.kaggle.com/datasets/ozertuu/santa-2026-verified-programs).
- [Asterios Panoras — Elf Programs and Experiments](https://www.kaggle.com/datasets/asteriospanoras/santa-2026-elf-programs-and-experiments), Apache-2.0.
- [Alex Chilton — Rudolph programs](https://www.kaggle.com/datasets/alexchilton/santa-2026-rudolph-programs), CC0-1.0.
- [Ishan Karnick — Frontier Programs](https://www.kaggle.com/datasets/ishankarnick/santa-2026-frontier-programs), Apache-2.0.
- [Viktor Barbarich — Value-Graph LNS programs](https://www.kaggle.com/datasets/viktorbarbarich/santa-2026-value-graph-lns-programs), CC0-1.0.
- [Farshid Amira — OpPrime Dataset](https://www.kaggle.com/datasets/farshidamira/opprime-dataset). Its latest checked output duplicated an already audited candidate file.
- [Ozertuu — Multi-Engine Frontier, 127,335](https://www.kaggle.com/code/ozertuu/santa-2026-multi-engine-frontier-lb-127-335). Kernel output run at 2026-11-27 10:40 UTC; exact replay 127,335.
- [Viktor Barbarich — Value-Graph LNS, 127,334](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-334), run at 10:45 UTC; exact replay 127,334.
- [Ishan Karnick — Frontier Programs, 127,340](https://www.kaggle.com/code/ishankarnick/santa-2026-frontier-programs-127-340), run at 10:33 UTC.
- [Goodpjw — Triwalk Live Annealing, 127,340](https://www.kaggle.com/code/goodpjw2008/santa-2026-triwalk-live-annealing-lb-127-340), run at 10:18 UTC and replayed locally. Later runs report 127,338 and 127,333 in their titles, but the output endpoint returned no CSV for those runs, so neither was replayed.
- [Viktor Barbarich — Value-Graph LNS, 127,340](https://www.kaggle.com/code/viktorbarbarich/santa-2026-value-graph-lns-in-c-127-340), run at 10:29 UTC.
- [Elias Shieh — Where 3,000 Steps Hide, 127,345](https://www.kaggle.com/code/b05204047elias/santa-2026-where-3-000-steps-hide-127-345), run at 09:47 UTC.
- [ByteTraveller — Verified Frontier, 127,356](https://www.kaggle.com/code/bytetraveller/santa-2026-127356-verified-frontier), run at 08:59 UTC.
- [RoyalAceCat — Public Frontier, 127,359](https://www.kaggle.com/code/royalacecat/santa-2026-public-frontier-score-127-359), run at 08:49 UTC.
- [Evgen Dvorkin — Inside the Elf’s Calculator, 127,361](https://www.kaggle.com/code/evgendvorkin/santa-2026-inside-the-elf-s-calculator), run at 08:52 UTC.
- [AADIGUPTA — Verified Programs, 127,357](https://www.kaggle.com/code/aadigupta7686/santa-2026-verified-programs-127-357), run at 08:47 UTC.

The manifest pins 91 unique files from 116 candidate paths; it lists 25 duplicate paths separately and records per-file source links and available retrieval/run versions. The official sample submission is excluded from the candidate pool. Raw Kaggle files and the generated portfolio stay outside Git.

## Optimizer ideas tested locally

- [Ross Wade — Santa 2026 Elf Calculator, Proved](https://www.kaggle.com/datasets/rosswade/santa-2026-elf-calculator-proved), CC0-1.0. Its value-walk code was used for a bounded pilot.
- [goodpjw2008 — Santa 2026 DAG-LNS programs](https://www.kaggle.com/datasets/goodpjw2008/santa-2026-dag-lns-programs), Apache-2.0. Its triwalk optimizer was used for a bounded pilot.
- [Atakan — Joint Recipes for Large Puzzles](https://www.kaggle.com/code/atakanaldemir/santa-2026-joint-recipes-for-large-puzzles) motivated a joint recipe search.
- Asterios’s jointcut and suffix tools were tested from the Apache-2.0 dataset above.
- Exact pilot scopes and results are stored in evals/value-walk-pilot.json, evals/rudolph-pilot.json, evals/jointcut-pilot.json, and evals/suffix-rebuild-pilot.json.

Notebook copies from earlier research remain local under research/notebooks and are excluded from Git. Their source pages and use notes are in research/notebooks/README.md. Follow each page’s license before redistributing notebook content.


An earlier Kaggle CLI search for Santa 2026 models returned none. The competition discussion URL was checked, but the available page retrieval returned no readable post text, so this research note does not rely on discussion claims.
