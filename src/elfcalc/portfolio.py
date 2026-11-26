from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

from .model import Program, Puzzle
from .validation import ProgramValidationError, validate_program


@dataclass(frozen=True, slots=True)
class Candidate:
    name: str
    programs: dict[str, Program]


def select_shortest_valid(
    puzzles: dict[str, Puzzle], candidates: list[Candidate]
) -> tuple[dict[str, Program], Counter[str]]:
    for candidate in candidates:
        extra = candidate.programs.keys() - puzzles.keys()
        if extra:
            raise ValueError(f"{candidate.name}: {len(extra)} unknown puzzle ID(s), including {min(extra)!r}")

    selected: dict[str, Program] = {}
    source_counts: Counter[str] = Counter()
    invalid: list[tuple[str, str, str]] = []

    for puzzle_id, puzzle in puzzles.items():
        best: tuple[str, Program] | None = None
        for candidate in candidates:
            program = candidate.programs.get(puzzle_id)
            if program is None:
                continue
            try:
                validate_program(puzzle, program)
            except ProgramValidationError as exc:
                invalid.append((candidate.name, puzzle_id, str(exc)))
                continue
            if best is None or len(program) < len(best[1]):
                best = (candidate.name, program)
        if best is None:
            details = "; ".join(f"{name}: {reason}" for name, pid, reason in invalid if pid == puzzle_id)
            raise ValueError(f"no valid program for {puzzle_id}" + (f" ({details})" if details else ""))
        name, program = best
        selected[puzzle_id] = program
        source_counts[name] += 1

    return selected, source_counts
