"""Audit individual program rows, including duplicate-ID candidate banks."""

from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from elfcalc.csvio import load_programs, load_puzzles, write_submission
from elfcalc.evaluation import evaluate
from elfcalc.optimizers import compact_live_register_peepholes
from elfcalc.validation import ProgramValidationError, validate_program


def _display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path.resolve())


def _files(
    paths: tuple[Path, ...], excluded: set[Path], skipped: list[dict[str, str]]
):
    seen: set[str] = set()
    for path in paths:
        candidates = sorted(path.rglob("*.csv")) if path.is_dir() else [path]
        for candidate in candidates:
            if candidate.resolve() in excluded or not candidate.is_file():
                continue
            try:
                content = candidate.read_bytes()
            except OSError as exc:
                skipped.append({"path": _display_path(candidate), "reason": str(exc)})
                continue
            digest = hashlib.sha256(content).hexdigest()
            if digest not in seen:
                seen.add(digest)
                yield candidate, content, digest


def audit_rows(
    puzzles_path: Path,
    frontier_path: Path,
    candidates: tuple[Path, ...],
    output_path: Path,
    report_path: Path,
    compact: bool = False,
) -> dict[str, object]:
    puzzles = load_puzzles(puzzles_path)
    programs = load_programs(frontier_path)
    baseline = evaluate(puzzles, programs)
    if not baseline.valid:
        raise ValueError("frontier must be a complete valid portfolio")

    frontier_hash = hashlib.sha256(frontier_path.read_bytes()).hexdigest()
    scanned = unknown = malformed = invalid_shorter = valid_shorter = compacted_rows = 0
    skipped_files: list[dict[str, str]] = []
    artifacts: list[dict[str, str]] = []
    original_lengths = {puzzle_id: len(program) for puzzle_id, program in programs.items()}

    excluded = {frontier_path.resolve(), output_path.resolve()}
    for path, content, digest in _files(candidates, excluded, skipped_files):
        try:
            handle = io.TextIOWrapper(io.BytesIO(content), encoding="utf-8-sig", newline="")
            reader = csv.DictReader(handle)
            if not {"id", "program"}.issubset(reader.fieldnames or []):
                skipped_files.append({"path": _display_path(path), "reason": "missing id/program columns"})
                continue
            artifacts.append({"path": _display_path(path), "sha256": digest})
            for row in reader:
                scanned += 1
                puzzle_id = row.get("id")
                if puzzle_id not in puzzles:
                    unknown += 1
                    continue
                try:
                    candidate = json.loads(row.get("program"))
                except (TypeError, json.JSONDecodeError):
                    malformed += 1
                    continue
                if not isinstance(candidate, list):
                    malformed += 1
                    continue
                if compact:
                    try:
                        compacted = compact_live_register_peepholes(puzzles[puzzle_id], candidate)
                    except ProgramValidationError:
                        if len(candidate) < len(programs[puzzle_id]):
                            invalid_shorter += 1
                        continue
                    compacted_rows += len(compacted) < len(candidate)
                    candidate = compacted
                if len(candidate) >= len(programs[puzzle_id]):
                    continue
                try:
                    validate_program(puzzles[puzzle_id], candidate)
                except ProgramValidationError:
                    invalid_shorter += 1
                    continue
                valid_shorter += 1
                programs[puzzle_id] = candidate
        except (OSError, UnicodeError, csv.Error) as exc:
            skipped_files.append({"path": _display_path(path), "reason": str(exc)})

    write_submission(output_path, puzzles, programs)
    result = evaluate(puzzles, programs)
    changes = [
        {
            "puzzle_id": puzzle_id,
            "previous_instructions": original_lengths[puzzle_id],
            "instructions": len(programs[puzzle_id]),
            "saved": original_lengths[puzzle_id] - len(programs[puzzle_id]),
        }
        for puzzle_id in puzzles
        if len(programs[puzzle_id]) < original_lengths[puzzle_id]
    ]
    report: dict[str, object] = {
        "checked_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "puzzles_sha256": hashlib.sha256(puzzles_path.read_bytes()).hexdigest(),
        "frontier_path": _display_path(frontier_path),
        "frontier_sha256": frontier_hash,
        "frontier_score": baseline.total_instructions,
        "candidate_files_unique": len(artifacts),
        "candidate_artifacts": artifacts,
        "rows_scanned": scanned,
        "unknown_rows": unknown,
        "malformed_rows": malformed,
        "invalid_shorter_rows": invalid_shorter,
        "valid_shorter_rows": valid_shorter,
        "compaction_enabled": compact,
        "rows_shortened_by_compactor": compacted_rows,
        "strict_row_updates": len(changes),
        "score": result.total_instructions,
        "valid": result.valid,
        "changes": changes,
        "skipped_files": skipped_files,
        "output_path": _display_path(output_path),
        "output_sha256": hashlib.sha256(output_path.read_bytes()).hexdigest(),
    }
    report_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "data/raw/puzzles.csv")
    parser.add_argument("--frontier", type=Path, required=True)
    parser.add_argument("--candidate", action="append", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--compact", action="store_true", help="compact each candidate before comparing it")
    args = parser.parse_args()

    report = audit_rows(
        args.puzzles, args.frontier, tuple(args.candidate), args.output, args.report, args.compact
    )
    print(json.dumps({key: report[key] for key in (
        "candidate_files_unique", "rows_scanned", "valid_shorter_rows", "invalid_shorter_rows",
        "rows_shortened_by_compactor", "strict_row_updates", "frontier_score", "score", "valid",
    )}, indent=2))
    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
