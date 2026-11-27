from __future__ import annotations

from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from .csvio import load_programs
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


def select_shortest_valid_files(
    puzzles: dict[str, Puzzle], candidate_paths: Iterable[str | Path]
) -> tuple[dict[str, Program], Counter[str]]:
    """Select the shortest valid programs while loading one candidate file at a time."""
    selected: dict[str, Program] = {}
    selected_sources: dict[str, str] = {}
    source_counts: Counter[str] = Counter()
    invalid: list[tuple[str, str, str]] = []

    for path in candidate_paths:
        name = str(path)
        programs = load_programs(Path(path))
        extra = programs.keys() - puzzles.keys()
        if extra:
            raise ValueError(f"{name}: {len(extra)} unknown puzzle ID(s), including {min(extra)!r}")

        for puzzle_id, program in programs.items():
            try:
                validate_program(puzzles[puzzle_id], program)
            except ProgramValidationError as exc:
                invalid.append((name, puzzle_id, str(exc)))
                continue
            if puzzle_id not in selected or len(program) < len(selected[puzzle_id]):
                old_source = selected_sources.get(puzzle_id)
                if old_source is not None:
                    source_counts[old_source] -= 1
                    if source_counts[old_source] == 0:
                        del source_counts[old_source]
                selected[puzzle_id] = program
                selected_sources[puzzle_id] = name
                source_counts[name] += 1

    missing = puzzles.keys() - selected.keys()
    if missing:
        puzzle_id = min(missing)
        details = "; ".join(
            f"{name}: {reason}" for name, invalid_id, reason in invalid if invalid_id == puzzle_id
        )
        raise ValueError(f"no valid program for {puzzle_id}" + (f" ({details})" if details else ""))

    return selected, source_counts
