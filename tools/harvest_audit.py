"""Audit every complete local candidate against a verified frontier.

The audit is intentionally conservative: it deduplicates files by SHA-256,
validates only rows that could improve the frontier, and writes a compact JSON
record plus a rebuilt submission. Raw Kaggle files remain outside Git.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from collections.abc import Iterator
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from elfcalc.csvio import (
    CsvFormatError,
    MissingProgramColumnsError,
    load_programs_bytes,
    load_puzzles,
    write_submission,
)
from elfcalc.evaluation import evaluate
from elfcalc.validation import ProgramValidationError, validate_program


def candidate_files(
    roots: tuple[Path, ...],
    puzzle_ids: set[str],
    excluded: tuple[Path, ...] = (),
    excluded_digests: tuple[str, ...] = (),
    skipped: list[dict[str, str]] | None = None,
) -> Iterator[tuple[Path, str, dict[str, object]]]:
    seen: set[str] = set(excluded_digests)
    skipped = skipped if skipped is not None else []
    excluded_paths = {path.resolve() for path in excluded}
    for root in roots:
        for path in root.rglob("*.csv"):
            if path.resolve() in excluded_paths:
                continue
            try:
                content = path.read_bytes()
                try:
                    programs = load_programs_bytes(content, path)
                except MissingProgramColumnsError:
                    continue
                except CsvFormatError as exc:
                    skipped.append({"path": str(path), "reason": str(exc)})
                    continue
                row_ids = list(programs)
                if len(row_ids) != len(puzzle_ids) or set(row_ids) != puzzle_ids:
                    skipped.append({"path": str(path), "reason": "candidate IDs do not exactly match puzzle IDs"})
                    continue
                digest = hashlib.sha256(content).hexdigest()
            except (OSError, UnicodeError, ValueError) as exc:
                skipped.append({"path": str(path), "reason": str(exc)})
                continue
            if digest not in seen:
                seen.add(digest)
                yield path, digest, programs


def audit(
    puzzles_path: Path,
    frontier_path: Path,
    roots: tuple[Path, ...],
    output_path: Path,
    report_path: Path,
) -> dict[str, object]:
    puzzles = load_puzzles(puzzles_path)
    frontier_bytes = frontier_path.read_bytes()
    selected = load_programs_bytes(frontier_bytes, frontier_path)
    frontier_digest = hashlib.sha256(frontier_bytes).hexdigest()
    base = evaluate(puzzles, selected)
    changes: list[dict[str, object]] = []
    invalid_rows = 0
    skipped_files: list[dict[str, str]] = []
    candidate_artifacts: list[dict[str, str]] = []
    candidates = candidate_files(
        roots,
        set(puzzles),
        (output_path, frontier_path),
        (frontier_digest,),
        skipped_files,
    )

    def display_path(path: Path) -> str:
        try:
            return path.resolve().relative_to(ROOT).as_posix()
        except ValueError:
            return str(path)

    for path, digest, programs in candidates:
        candidate_artifacts.append({"path": display_path(path), "sha256": digest})
        for puzzle_id, program in programs.items():
            try:
                validate_program(puzzles[puzzle_id], program)
            except ProgramValidationError:
                invalid_rows += 1
                continue
            if puzzle_id not in selected or len(program) >= len(selected[puzzle_id]):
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

    skipped_files = [
        {"path": display_path(Path(entry["path"])), "reason": entry["reason"]}
        for entry in skipped_files
    ]

    write_submission(output_path, puzzles.keys(), selected)
    result = evaluate(puzzles, selected)
    report = {
        "checked_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "puzzles_sha256": hashlib.sha256(puzzles_path.read_bytes()).hexdigest(),
        "frontier_sha256": frontier_digest,
        "frontier_path": display_path(frontier_path),
        "frontier_score": base.total_instructions,
        "candidate_files_unique": len(candidate_artifacts),
        "candidate_artifacts": candidate_artifacts,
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


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--puzzles",
        type=Path,
        default=ROOT / "data/raw/puzzles.csv",
        help="official puzzle CSV",
    )
    parser.add_argument(
        "--frontier",
        type=Path,
        default=ROOT / "work/merge-current-1201.csv",
        help="exact-valid frontier CSV to improve",
    )
    parser.add_argument(
        "--root",
        dest="roots",
        action="append",
        type=Path,
        help="candidate directory; repeat for multiple directories",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=ROOT / "work/harvest-audit.csv",
        help="rebuilt submission CSV",
    )
    parser.add_argument(
        "--report",
        type=Path,
        default=ROOT / "evals/harvest-audit.json",
        help="compact JSON provenance report",
    )
    return parser


if __name__ == "__main__":
    args = _parser().parse_args()
    roots = tuple(args.roots or (ROOT / "data/raw", ROOT / "work/kaggle-refresh"))
    record = audit(args.puzzles, args.frontier, roots, args.output, args.report)
    print(json.dumps({key: record[key] for key in ("candidate_files_unique", "strict_row_updates", "frontier_score", "score", "valid")}, indent=2))
