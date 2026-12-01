"""Audit every complete local candidate against a verified frontier.

The audit is intentionally conservative: it deduplicates files by SHA-256,
validates only rows that could improve the frontier, and writes a compact JSON
record plus a rebuilt submission. Raw Kaggle files remain outside Git.
"""

from __future__ import annotations

import csv
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from elfcalc.csvio import CsvFormatError, load_programs, load_puzzles, write_submission
from elfcalc.evaluation import evaluate
from elfcalc.validation import ProgramValidationError, validate_program


def candidate_files(roots: tuple[Path, ...], puzzle_count: int) -> list[Path]:
    seen: set[str] = set()
    result: list[Path] = []
    for root in roots:
        for path in root.rglob("*.csv"):
            try:
                with path.open(newline="", encoding="utf-8-sig") as handle:
                    header = next(csv.reader(handle), None)
                if not header or not {"id", "program"}.issubset(header):
                    continue
                with path.open(newline="", encoding="utf-8-sig") as handle:
                    if sum(1 for _ in handle) - 1 < puzzle_count:
                        continue
                digest = hashlib.sha256(path.read_bytes()).hexdigest()
            except (OSError, UnicodeError, ValueError):
                continue
            if digest not in seen:
                seen.add(digest)
                result.append(path)
    return result


def audit(
    puzzles_path: Path,
    frontier_path: Path,
    roots: tuple[Path, ...],
    output_path: Path,
    report_path: Path,
) -> dict[str, object]:
    puzzles = load_puzzles(puzzles_path)
    selected = load_programs(frontier_path)
    base = evaluate(puzzles, selected)
    changes: list[dict[str, object]] = []
    invalid_rows = 0
    files = candidate_files(roots, len(puzzles))
    skipped_files: list[dict[str, str]] = []

    def display_path(path: Path) -> str:
        try:
            return path.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            return str(path)

    for path in files:
        try:
            programs = load_programs(path)
        except (CsvFormatError, OSError, UnicodeError, ValueError) as exc:
            skipped_files.append({"path": display_path(path), "reason": str(exc)})
            continue
        for puzzle_id, program in programs.items():
            if puzzle_id not in selected or len(program) >= len(selected[puzzle_id]):
                continue
            try:
                validate_program(puzzles[puzzle_id], program)
            except ProgramValidationError:
                invalid_rows += 1
                continue
            changes.append(
                {
                    "puzzle_id": puzzle_id,
                    "previous_instructions": len(selected[puzzle_id]),
                    "instructions": len(program),
                    "source": display_path(path),
                }
            )
            selected[puzzle_id] = program

    write_submission(output_path, puzzles.keys(), selected)
    result = evaluate(puzzles, selected)
    report = {
        "checked_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "frontier_path": display_path(frontier_path),
        "frontier_score": base.total_instructions,
        "candidate_files_unique": len(files),
        "skipped_files": skipped_files,
        "skipped_file_count": len(skipped_files),
        "invalid_candidate_rows": invalid_rows,
        "strict_row_updates": len(changes),
        "score": result.total_instructions,
        "valid": result.valid,
        "output_path": display_path(output_path),
        "output_sha256": hashlib.sha256(output_path.read_bytes()).hexdigest(),
        "changes": changes,
    }
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    record = audit(
        ROOT / "data/raw/puzzles.csv",
        ROOT / "work/merge-current-1201.csv",
        (ROOT / "data/raw", ROOT / "work/kaggle-refresh"),
        ROOT / "work/harvest-all-20261201.csv",
        ROOT / "evals/harvest-all-20261201.json",
    )
    print(json.dumps({key: record[key] for key in ("candidate_files_unique", "strict_row_updates", "frontier_score", "score", "valid")}, indent=2))
