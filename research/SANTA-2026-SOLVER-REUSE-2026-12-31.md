# Santa 2026 solver reuse and repository audit

Checked 2026-12-31 11:58 UTC. This note records the official competition rules and the public repository state available at that time. It is a source audit, not a ruling on prize eligibility.

## Repository and license

- GitHub `main` resolved to commit [`0b8ce7863d0464a0d57780198850dda66f6edd8a`](https://github.com/ZQ051031/kaggle-santa-2026/commit/0b8ce7863d0464a0d57780198850dda66f6edd8a), committed 2026-11-21 15:35:22 UTC. `git ls-remote` and GitHub's [commits API](https://api.github.com/repos/ZQ051031/kaggle-santa-2026/commits/main) agreed on the SHA at the check time.
- GitHub identifies the repository license as `Apache-2.0`; the pinned [LICENSE file](https://github.com/ZQ051031/kaggle-santa-2026/blob/0b8ce7863d0464a0d57780198850dda66f6edd8a/LICENSE) contains the Apache License 2.0 text. Apache 2.0 grants rights to use, modify, and redistribute the work subject to its conditions, including retaining applicable notices and marking modified files. See the [official license text](https://www.apache.org/licenses/LICENSE-2.0).
- This verifies the repository's declared source license. It does not independently establish the provenance or licensing of any third-party material later incorporated into a submission.

## Competition rules that matter

The [official rules page](https://www.kaggle.com/competitions/santa-2026/rules) currently states:

- **B.5(a), winners' license:** a winner must license the winning Submission and source used to generate it under CC BY 4.0 or Apache 2.0. It excepts input data or pretrained models with incompatible licenses. **B.5(c)** allows the sponsor to require a reproducible method description and a code repository with complete instructions.
- **C.6(a), private code sharing:** privately sharing competition code during the competition is prohibited unless the website or competition-specific rules permit it. **C.6(b)** says the Submission and generating source must use the open-source license presented on the competition website, without commercial-use restrictions.
- **C.14(a), originality and rights:** entrants warrant that the Submission is their own original work and that they are its sole and exclusive owner and rights holder, with the right to make it and grant the required licenses; they also warrant against infringement of third-party rights.
- **B.4, competition data:** the data may be used for competition and other purposes, but participants must not publish or redistribute it to people who have not accepted the rules.

These clauses do not expressly answer whether using a public Apache-licensed solver, incorporating its generated instruction sequences, or both satisfies C.14(a). An Apache license permits code use under its terms; it does not by itself settle Kaggle prize eligibility or establish rights in generated programs. Use and attribution can be documented, but do not describe reuse as prize-eligible based on this license alone.

As a current check of the official forum, Kaggle discussion [766518, “Clarification on medal eligibility when reusing publicly shared instruction sequences”](https://www.kaggle.com/competitions/santa-2026/discussion/766518) had zero comments on 2026-12-31. The related [760527 thread about public program CSVs and winner licensing](https://www.kaggle.com/competitions/santa-2026/discussion/760527) had participant comments but no host clarification in the retrieved thread. The eligibility question therefore remains unresolved in the public sources checked.

## Method and limits at the pinned commit

The pinned [README](https://github.com/ZQ051031/kaggle-santa-2026/blob/0b8ce7863d0464a0d57780198850dda66f6edd8a/README.md) describes a dependency-free Python solver that constructs each puzzle one target at a time. Its [solver](https://github.com/ZQ051031/kaggle-santa-2026/blob/0b8ce7863d0464a0d57780198850dda66f6edd8a/elfcalc/solver.py) builds a one-instruction closure from current register values, takes direct one- and two-instruction hits, then uses a [backward beam planner and exact search](https://github.com/ZQ051031/kaggle-santa-2026/blob/0b8ce7863d0464a0d57780198850dda66f6edd8a/elfcalc/search.py) to decompose targets through divisors and available remainders or search tiny puzzles. It adds randomized strategy portfolios/restarts, dead-code pruning, and replay validation. The companion [scorer](https://github.com/ZQ051031/kaggle-santa-2026/blob/0b8ce7863d0464a0d57780198850dda66f6edd8a/score.py) checks the submission schema and arithmetic legality.

The README says the real scored competition data is not included. Its reported runs cover a worked example and a synthetic 100-puzzle set; it explicitly says the real Kaggle score was not measured and no submission was made. The reported synthetic results are not evidence of performance on the official 1,000-puzzle set.

## Sources and method

- Official rules and discussion content were read from Kaggle's public competition pages; the current forum state was also checked through the Kaggle CLI (`competitions topics show`).
- The repository head was checked using `git ls-remote` and the public GitHub commits API. Repository files were read at the pinned SHA.
- No source code or Kaggle competition data was copied into this note.

## Fresh public scan and candidate audit — 2026-12-31 13:49 UTC

- The refreshed public leaderboard still has Cong Lu at **118,087** and Isaiah @ Tufa Labs at **118,088**. The public kernel search found no solver from either team.
- Alex Chilton's [Rudolph register allocator](https://www.kaggle.com/code/alexchilton/rudolph-the-red-nosed-register-allocator) is marked Apache-2.0 and reports 123,592. Its output was checked against the 123,525 frontier; it contributed no strictly shorter row. The exact audit is `evals/wave223-alex-register-allocator-audit.json`.
- New Boruikang and other public kernels were not downloaded where their license or method provenance could not be verified. A new discussion (#775171) had no comments in the public scan.
- No host answer resolving the reuse/originality question was found. Recording a source and its license does not establish prize eligibility.

## Fresh public artifact audit — 2026-12-31 15:22 UTC

- The current frontier at the start of this audit was **123,525**. Two independent CLI refreshes found three strict row reductions and replayed the merged portfolio at **123,521** across all 1,000 puzzles.
- The first artifact set used Banany's Triwalk output for `scored_0622` (149→148) and `scored_0836` (169→167), plus Sefa's Hyperwalk output for `scored_0587` (137→136). The later refresh found the same rows through Avazaku's shift-the-blocks output and Sanpier's verified merge output. Exact audit reports: `evals/wave223-public-refresh-audit.json` and `evals/wave223-public-refresh-latest-audit.json`.
- Alex Chilton's updated Rudolph dataset is explicitly marked CC0-1.0 by Kaggle; its row candidates did not shorten the frontier. This dataset license does not determine the license or eligibility of the other public outputs.
- A further scan downloaded ten datasets: six marked Apache-2.0, one CC0-1.0, one CC-BY-SA-4.0, and two marked `other`. Fourteen unique portfolio CSVs replayed without invalid shorter rows and supplied no update beyond 123,521; see `evals/wave223-public-next-audit.json`.
- Submission **60776534** is COMPLETE at 123,521 after exact replay. The current leader remains Cong Lu at **118,087**; top 1 is not reached.
- Public-source reuse eligibility remains unresolved. Preserve the source paths and do not present these audit results as a prize-eligibility ruling.
