from __future__ import annotations

import argparse
from pathlib import Path

from .csvio import load_programs, load_puzzles, write_submission
from .evaluation import evaluate
from .portfolio import Candidate, select_shortest_valid


def _report(path: Path, result) -> None:
    status = "VALID" if result.valid else "INVALID"
    print(f"{path}: {status}; {result.total_instructions:,} instructions; {result.puzzle_count:,} puzzles")
    if result.missing:
        print(f"  missing rows: {len(result.missing)}")
    if result.extra:
        print(f"  extra rows: {len(result.extra)}")
    for puzzle_id, reason in list(result.invalid.items())[:10]:
        print(f"  {puzzle_id}: {reason}")
    if len(result.invalid) > 10:
        print(f"  ... and {len(result.invalid) - 10} more invalid rows")


def main() -> int:
    parser = argparse.ArgumentParser(prog="elfcalc")
    subparsers = parser.add_subparsers(dest="command", required=True)

    evaluate_parser = subparsers.add_parser("evaluate", help="validate and score one or more CSVs")
    evaluate_parser.add_argument("--puzzles", type=Path, default=Path("data/raw/puzzles.csv"))
    evaluate_parser.add_argument("candidates", nargs="+", type=Path)

    build_parser = subparsers.add_parser("build", help="merge candidates by shortest valid program")
    build_parser.add_argument("--puzzles", type=Path, default=Path("data/raw/puzzles.csv"))
    build_parser.add_argument("--output", type=Path, default=Path("data/processed/submission.csv"))
    build_parser.add_argument("candidates", nargs="+", type=Path)

    args = parser.parse_args()
    puzzles = load_puzzles(args.puzzles)
    if args.command == "evaluate":
        all_valid = True
        for path in args.candidates:
            result = evaluate(puzzles, load_programs(path))
            _report(path, result)
            all_valid &= result.valid
        return 0 if all_valid else 1

    candidates = [Candidate(str(path), load_programs(path)) for path in args.candidates]
    programs, source_counts = select_shortest_valid(puzzles, candidates)
    write_submission(args.output, puzzles.keys(), programs)
    result = evaluate(puzzles, programs)
    _report(args.output, result)
    print("Selected rows:")
    for name, count in source_counts.most_common():
        print(f"  {name}: {count}")
    return 0 if result.valid else 1
