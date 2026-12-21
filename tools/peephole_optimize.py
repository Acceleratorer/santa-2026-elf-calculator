"""Run exact dead-code, CSE, and two-to-one rewrites on a submission CSV."""

from __future__ import annotations

import argparse
import hashlib
import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from elfcalc.csvio import load_programs, load_puzzles, write_submission
from elfcalc.evaluation import evaluate
from elfcalc.optimizers import compact_live_register_peepholes


def _display_path(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        return str(path.resolve())


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "data/raw/puzzles.csv")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    programs = load_programs(args.input)
    before = evaluate(puzzles, programs)
    if not before.valid:
        raise ValueError(f"input must be a complete valid portfolio: {before}")

    started = time.perf_counter()
    optimized = {
        puzzle_id: compact_live_register_peepholes(puzzle, programs[puzzle_id])
        for puzzle_id, puzzle in puzzles.items()
    }
    write_submission(args.output, puzzles, optimized)
    after = evaluate(puzzles, optimized)
    changes = [
        {
            "puzzle_id": puzzle_id,
            "previous_instructions": len(programs[puzzle_id]),
            "instructions": len(optimized[puzzle_id]),
            "saved": len(programs[puzzle_id]) - len(optimized[puzzle_id]),
        }
        for puzzle_id in puzzles
        if len(optimized[puzzle_id]) < len(programs[puzzle_id])
    ]
    report = {
        "method": "exact DCE, duplicate live-value forwarding, and two-to-one live-register rewrite",
        "puzzle_count": len(puzzles),
        "input_path": _display_path(args.input),
        "input_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
        "baseline_score": before.total_instructions,
        "score": after.total_instructions,
        "valid": after.valid,
        "strict_row_updates": len(changes),
        "instructions_saved": before.total_instructions - after.total_instructions,
        "changes": changes,
        "output_path": _display_path(args.output),
        "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in (
        "puzzle_count", "baseline_score", "score", "valid", "strict_row_updates",
        "instructions_saved", "elapsed_seconds", "output_sha256",
    )}, indent=2))
    return 0 if after.valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
