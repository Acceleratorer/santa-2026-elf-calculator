# Whole-DAG LNS source audit

Checked 2026-12-31 16:05 UTC. This note records source provenance and the upstream CLI behavior
before a local frontier trial. It is not a performance result or a prize-eligibility ruling.

## Pinned source and provenance

- The public repository
  [`Juan-Severiano/santa-2026`](https://github.com/Juan-Severiano/santa-2026) was checked at
  commit
  [`ac55f36a508add0eb121b57f69a584ea90be49a1`](https://github.com/Juan-Severiano/santa-2026/commit/ac55f36a508add0eb121b57f69a584ea90be49a1).
- [`rust/lns.rs`](https://github.com/Juan-Severiano/santa-2026/blob/ac55f36a508add0eb121b57f69a584ea90be49a1/rust/lns.rs)
  declares `SPDX-License-Identifier: Apache-2.0`. Its header describes a whole-value-graph LNS
  adapted from goodpjw2008's `elfopt.cpp`, dataset version 49, and credits prvsiyan for the
  value-DAG neighborhood design.
- The upstream
  [`THIRD_PARTY.md`](https://github.com/Juan-Severiano/santa-2026/blob/ac55f36a508add0eb121b57f69a584ea90be49a1/THIRD_PARTY.md#L168-L191)
  says LNS also reuses the repair and register allocator in
  [`rust/repair.rs`](https://github.com/Juan-Severiano/santa-2026/blob/ac55f36a508add0eb121b57f69a584ea90be49a1/rust/repair.rs),
  attributed to Tony Li and konbu17, and says the translation retains Apache 2.0 notices and
  credits. The repository contains an Apache 2.0 text under `licenses/`; it has no root
  `LICENSE` file in the inspected checkout. Treat the file-level declarations and attribution as
  the scope of this audit, not as a blanket license claim about every repository artifact.
- Kaggle's official [competition rules](https://www.kaggle.com/competitions/santa-2026/rules)
  include originality and rights language for entries and additional source-license requirements
  for potential winners. An upstream code license does not by itself decide whether a derivative
  or a generated program meets those competition terms; retain provenance and do not claim a
  prize-eligibility determination from this audit.

## What `flags=16` does

- The source CLI takes positional `seed milliseconds flags`. Bit 16 enables atomic multi-output
  frontier reconstruction. With bit 16 alone, the source disables the ordinary single-root LNS
  walk, leaving the frontier pass as the search path. Bits 1, 2, 4, and 8 enable helper roots,
  plateau moves, deeper search, and kicks respectively.
- A frontier candidate removes a dependency cut for several ports and rebuilds those outputs
  together, charging the union of new dependencies once. The implementation also samples blocks
  of actual targets with sizes 3, 4, 6, and 8. These are source-level capabilities, not evidence
  that the target frontier has an improving cut.
- The input protocol is the single-hint token format documented in the source; output includes
  one program per input puzzle and JSON metrics on stderr. The caller still needs to translate
  the project CSV/puzzle data to that protocol and validate output independently.

## Competition fit and test gate

The official [Santa 2026 overview](https://www.kaggle.com/competitions/santa-2026) defines the
objective as minimizing the sum of instruction counts over all 1,000 scored puzzles. It counts
every instruction and requires legal arithmetic programs that produce every target. Therefore,
upstream logs or per-row output are only candidate evidence: accept a change only after the
repository validator checks it and an exact replay of the merged 1,000-row submission confirms a
strictly lower total.

The later Wave224 CPU run compiled the source and searched the exact-valid 123,521 frontier.
Flag 16 covered all 1,000 rows (2,000 ms for the 250 longest, 1,000 ms for the other 750); flag
20 searched the 250 longest at 2,000 ms each. Every emitted candidate passed validation. There
were zero strict row updates, zero failed rows, and every merged candidate replayed to the same
123,521 hash. See evals/wave224-lns-audit.json. The verified best was resubmitted as Kaggle
60779159 and completed at 123,521; see evals/submission-60779159.json. This is a negative result
for these flags, seeds and budgets, not proof that every LNS search schedule is exhausted.
