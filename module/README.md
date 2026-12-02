# Module map

The implementation modules live in [`src/elfcalc/`](../src/elfcalc/):

- `model.py` — puzzle and program data types.
- `validation.py` — exact competition referee.
- `csvio.py` — bounded CSV parsing and atomic submission writing.
- `portfolio.py` — shortest-valid portfolio selection.
- `evaluation.py` — score and validity reports.
- `optimizers.py` — deterministic local pruning helpers.
- `cli.py` — `evaluate` and `build` commands.

Native optimizer experiments are launched through [`tools/native_optimize.py`](../tools/native_optimize.py).

Candidate refreshes are audited with [`tools/harvest_audit.py`](../tools/harvest_audit.py),
which accepts explicit `--frontier` and repeated `--root` arguments and writes
hash-pinned provenance under `evals/`.
