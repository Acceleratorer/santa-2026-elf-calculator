"""Run a line-oriented native optimizer and merge strict improvements.

The upstream Kaggle drivers use shell redirection, which is fragile when the
workspace path contains spaces. This runner keeps process arguments and pipes
in Python so the same optimizer can be replayed on Windows and CI.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shlex
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from elfcalc.csvio import load_programs, load_puzzles, write_submission
from elfcalc.evaluation import evaluate
from elfcalc.validation import validate_program


def encode(puzzle, program) -> str:
    header = [
        "P",
        puzzle.id,
        str(len(puzzle.starting_values)),
        *(str(value) for value in puzzle.starting_values),
        str(len(puzzle.targets)),
        *(str(value) for value in puzzle.targets),
        str(puzzle.value_limit),
        str(puzzle.registers),
        str(len(program)),
    ]
    body = ["%s %d %d %d" % tuple(instruction) for instruction in program]
    return " ".join(header) + "\n" + "\n".join(body) + "\n"


def parse_results(text: str) -> dict[str, list[list[object]]]:
    lines = text.splitlines()
    results: dict[str, list[list[object]]] = {}
    index = 0
    while index < len(lines):
        fields = lines[index].split()
        if len(fields) >= 4 and fields[0] == "R":
            puzzle_id, count = fields[1], int(fields[3])
            program = []
            for row in lines[index + 1 : index + 1 + count]:
                operator, left, right, destination = row.split()
                program.append([operator, int(left), int(right), int(destination)])
            results[puzzle_id] = program
            index += count + 1
        else:
            index += 1
    return results


def run_one(binary: Path, seconds: float, extra: list[str], payload: str, puzzle_count: int) -> dict[str, list[list[object]]]:
    seed = int(hashlib.sha256(payload.encode()).hexdigest()[:8], 16)
    completed = subprocess.run(
        [str(binary), "--time", str(seconds), "--seed", str(seed), *extra],
        input=payload,
        capture_output=True,
        text=True,
        timeout=max(60.0, seconds * puzzle_count * 1.5 + 30.0),
        check=False,
    )
    if completed.returncode:
        raise RuntimeError(completed.stderr[-500:] or f"native optimizer exited {completed.returncode}")
    return parse_results(completed.stdout)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "data/raw/puzzles.csv")
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--binary", type=Path, required=True)
    parser.add_argument("--ids", type=Path, help="one puzzle ID per line")
    parser.add_argument("--count", type=int, default=250, help="longest puzzles when --ids is omitted")
    parser.add_argument("--seconds", type=float, default=8.0)
    parser.add_argument("--jobs", type=int, default=8)
    parser.add_argument("--extra", default="")
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    programs = load_programs(args.input)
    if args.ids:
        ids = [line.strip() for line in args.ids.read_text().splitlines() if line.strip()]
    else:
        ids = sorted(puzzles, key=lambda puzzle_id: -len(programs[puzzle_id]))[: args.count]
    ids = [puzzle_id for puzzle_id in ids if puzzle_id in puzzles and puzzle_id in programs]
    shards = [[] for _ in range(max(1, min(args.jobs, len(ids))))]
    for index, puzzle_id in enumerate(ids):
        shards[index % len(shards)].append(puzzle_id)
    extra = shlex.split(args.extra)

    def run_shard(shard: list[str]) -> dict[str, list[list[object]]]:
        payload = "".join(encode(puzzles[puzzle_id], programs[puzzle_id]) for puzzle_id in shard)
        return run_one(args.binary, args.seconds, extra, payload, len(shard))

    improvements: dict[str, list[list[object]]] = {}
    with ThreadPoolExecutor(max_workers=len(shards)) as executor:
        for result in executor.map(run_shard, shards):
            for puzzle_id, candidate in result.items():
                if puzzle_id not in programs or len(candidate) >= len(programs[puzzle_id]):
                    continue
                validate_program(puzzles[puzzle_id], candidate)
                improvements[puzzle_id] = candidate
    programs.update(improvements)
    write_submission(args.output, puzzles.keys(), programs)
    result = evaluate(puzzles, programs)
    print(json.dumps({
        "optimized_puzzles": len(ids),
        "strict_improvements": len(improvements),
        "score": result.total_instructions,
        "valid": result.valid,
        "output": str(args.output),
    }, indent=2))
    return 0 if result.valid else 1


if __name__ == "__main__":
    raise SystemExit(main())
