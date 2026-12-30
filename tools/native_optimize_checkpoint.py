"""Checkpointing line-oriented native optimizer.

Unlike the batch runner, this launches one puzzle per native process and writes
the current complete portfolio after every completed puzzle. A stopped run
therefore leaves a replayable CSV and JSON report instead of losing all work.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shlex
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from elfcalc.csvio import load_programs, load_puzzles, write_submission
from elfcalc.evaluation import evaluate
from elfcalc.validation import validate_program


def encode(puzzle, program) -> str:
    header = [
        "P", puzzle.id, str(len(puzzle.starting_values)),
        *(str(value) for value in puzzle.starting_values),
        str(len(puzzle.targets)), *(str(value) for value in puzzle.targets),
        str(puzzle.value_limit), str(puzzle.registers), str(len(program)),
    ]
    body = ["%s %d %d %d" % tuple(instruction) for instruction in program]
    return " ".join(header) + "\n" + "\n".join(body) + "\n"


def parse_one(text: str, puzzle_id: str):
    lines = text.splitlines()
    for index, line in enumerate(lines):
        fields = line.split()
        if len(fields) < 4 or fields[0] not in {"R", "V"} or fields[1] != puzzle_id:
            continue
        count = int(fields[3])
        program = []
        for row in lines[index + 1:index + 1 + count]:
            operator, left, right, destination = row.split()
            program.append([operator, int(left), int(right), int(destination)])
        return program
    return None


def run_one(binary: Path, puzzle, program, seconds: float, extra: list[str]):
    seed = int(hashlib.sha256(f"{puzzle.id}:{program}".encode()).hexdigest()[:8], 16)
    completed = subprocess.run(
        [str(binary), "--time", str(seconds), "--seed", str(seed), *extra],
        input=encode(puzzle, program), capture_output=True, text=True,
        timeout=max(60.0, seconds * 4 + 30.0), check=False,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr[-500:] or f"native optimizer exited {completed.returncode}")
    candidate = parse_one(completed.stdout, puzzle.id)
    if candidate is None:
        return None
    validate_program(puzzle, candidate)
    return candidate


def atomic_write(path: Path, puzzles, programs):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", newline="", dir=path.parent,
                                     prefix=path.name + ".", suffix=".tmp", delete=False) as handle:
        tmp = Path(handle.name)
    try:
        write_submission(tmp, puzzles.keys(), programs)
        tmp.replace(path)
    finally:
        if tmp.exists():
            tmp.unlink()


def atomic_json_write(path: Path, value: object):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent,
                                     prefix=path.name + ".", suffix=".tmp", delete=False) as handle:
        tmp = Path(handle.name)
        json.dump(value, handle, indent=2)
        handle.write("\n")
    try:
        tmp.replace(path)
    finally:
        if tmp.exists():
            tmp.unlink()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "data/raw/puzzles.csv")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--report", type=Path, required=True)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--ids", type=Path)
    parser.add_argument("--count", type=int, default=240)
    parser.add_argument("--seconds", type=float, default=8.0)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--extra", default="")
    parser.add_argument("--resume", action="store_true",
                        help="resume from --output and its .state.json sidecar")
    parser.add_argument("--state", type=Path,
                        help="progress sidecar (defaults to output with .state.json suffix)")
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    input_programs = load_programs(args.input)
    baseline = evaluate(puzzles, input_programs)
    if not baseline.valid:
        raise ValueError("input must be a complete valid portfolio")
    state_path = args.state or args.output.with_suffix(".state.json")
    completed_ids: set[str] = set()
    programs = input_programs
    if args.resume and args.output.exists():
        programs = load_programs(args.output)
        resumed = evaluate(puzzles, programs)
        if not resumed.valid:
            raise ValueError("resume output must be a complete valid portfolio")
        if state_path.exists():
            state = json.loads(state_path.read_text(encoding="utf-8"))
            completed_ids = {str(value) for value in state.get("completed_ids", [])}
    if args.ids:
        ids = [line.strip() for line in args.ids.read_text().splitlines() if line.strip()]
    else:
        ids = sorted(programs, key=lambda puzzle_id: -len(programs[puzzle_id]))[:args.count]
    ids = [puzzle_id for puzzle_id in ids
           if puzzle_id in puzzles and puzzle_id in programs and puzzle_id not in completed_ids]
    extra = shlex.split(args.extra)
    started = time.time()
    improvements = {}
    errors = []
    # Keep the input untouched and checkpoint into the requested output.
    atomic_write(args.output, puzzles, programs)
    atomic_json_write(state_path, {"completed_ids": sorted(completed_ids),
                                   "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()})

    def work(puzzle_id):
        current = list(programs[puzzle_id])
        try:
            candidate = run_one(args.binary, puzzles[puzzle_id], current, args.seconds, extra)
            if candidate is not None and len(candidate) < len(current):
                return puzzle_id, candidate, None
            return puzzle_id, None, None
        except Exception as exc:  # preserve successful siblings when one process fails
            return puzzle_id, None, repr(exc)

    completed_count = 0
    with ThreadPoolExecutor(max_workers=max(1, min(args.jobs, len(ids)))) as executor:
        futures = [executor.submit(work, puzzle_id) for puzzle_id in ids]
        for future in as_completed(futures):
            puzzle_id, candidate, error = future.result()
            completed_count += 1
            if error:
                errors.append({"puzzle_id": puzzle_id, "error": error})
            elif candidate is not None and len(candidate) < len(programs[puzzle_id]):
                previous_length = len(programs[puzzle_id])
                programs[puzzle_id] = candidate
                improvements[puzzle_id] = {"instructions": len(candidate),
                                           "saved": previous_length - len(candidate)}
            if error is None:
                completed_ids.add(puzzle_id)
            # Every completed puzzle gets a durable checkpoint, including no-op runs.
            atomic_write(args.output, puzzles, programs)
            atomic_json_write(state_path, {"completed_ids": sorted(completed_ids),
                                           "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()})
            print(json.dumps({"completed": completed_count, "total": len(ids),
                              "puzzle_id": puzzle_id,
                              "strict_updates": len(improvements)}, separators=(",", ":")), flush=True)

    result = evaluate(puzzles, programs)
    report = {
        "checked_at_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "input": str(args.input),
        "input_sha256": hashlib.sha256(args.input.read_bytes()).hexdigest(),
        "output": str(args.output),
        "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest(),
        "binary": str(args.binary),
        "ids": len(ids),
        "seconds_per_puzzle": args.seconds,
        "jobs": args.jobs,
        "extra": extra,
        "baseline_score": baseline.total_instructions,
        "score": result.total_instructions,
        "valid": result.valid,
        "strict_updates": len(improvements),
        "instructions_saved": baseline.total_instructions - result.total_instructions,
        "changes": [{"puzzle_id": puzzle_id, **change}
                     for puzzle_id, change in improvements.items()],
        "errors": errors,
        "elapsed_seconds": round(time.time() - started, 3),
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: report[key] for key in ("baseline_score", "score", "valid",
                                                    "strict_updates", "instructions_saved",
                                                    "elapsed_seconds")}, indent=2))
    return 0 if result.valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
