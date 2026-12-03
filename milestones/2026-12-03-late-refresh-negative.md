# Milestone — late Kaggle refresh and optimizer timeout

**Date:** 2026-12-03 UTC

The newest public artifacts were checked against the exact-valid 125,233
frontier:

- Ishan's dataset updated at 23:54 UTC: 1 unique complete portfolio, 0
  invalid rows, and 0 strict updates.
- Ishan's 01:00 UTC dataset refresh also supplied 0 strict updates.
- Avazaku's live-range compactor output: 1 unique complete portfolio, 0
  invalid rows, and 0 strict updates.
- Alex Chilton's completed Rudolph kernel: merged and polished output at
  125,233; 1 unique complete portfolio, 0 invalid rows, and 0 strict updates.

The Asterios pair/group optimizer was bounded on the longest practice puzzle.
The 180-second single-row run was exact-valid but tied at 313 instructions;
the earlier 20-row run timed out after 600 seconds before emitting a
candidate. These are runtime negative controls, not scored improvements.

The current exact-valid frontier remains **125,233 instructions**. Kaggle CLI
reports `ghostmaxxx` at **122,988**; the verified gap is **2,245**. No
submission was made because every new candidate tied the frontier.

Evidence:

- [`evals/harvest-20261204-ishan-audit.json`](../evals/harvest-20261204-ishan-audit.json)
- [`evals/harvest-20261204-ishan-0100-audit.json`](../evals/harvest-20261204-ishan-0100-audit.json)
- [`evals/harvest-20261204-avazaku-audit.json`](../evals/harvest-20261204-avazaku-audit.json)
- [`evals/harvest-20261204-alex-final-audit.json`](../evals/harvest-20261204-alex-final-audit.json)
- [`evals/harvest-20261204-late-audit.json`](../evals/harvest-20261204-late-audit.json)
- [`evals/harvest-20261204-xray-audit.json`](../evals/harvest-20261204-xray-audit.json)
- `work/asterios-pair-practice-0018.json`
