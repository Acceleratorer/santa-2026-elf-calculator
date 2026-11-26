from __future__ import annotations

from dataclasses import dataclass

from .model import Program, Puzzle
from .validation import ProgramValidationError, validate_program


@dataclass(frozen=True, slots=True)
class Evaluation:
    puzzle_count: int
    total_instructions: int
    invalid: dict[str, str]
    missing: tuple[str, ...]
    extra: tuple[str, ...]

    @property
    def valid(self) -> bool:
        return not self.invalid and not self.missing and not self.extra


def evaluate(puzzles: dict[str, Puzzle], programs: dict[str, Program]) -> Evaluation:
    missing = tuple(sorted(puzzles.keys() - programs.keys()))
    extra = tuple(sorted(programs.keys() - puzzles.keys()))
    invalid: dict[str, str] = {}
    total = 0
    for puzzle_id, puzzle in puzzles.items():
        if puzzle_id not in programs:
            continue
        program = programs[puzzle_id]
        try:
            validate_program(puzzle, program)
        except ProgramValidationError as exc:
            invalid[puzzle_id] = str(exc)
        else:
            total += len(program)
    return Evaluation(len(puzzles), total, invalid, missing, extra)
