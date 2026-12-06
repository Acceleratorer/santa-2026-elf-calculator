from __future__ import annotations

import csv
import io
import json
import os
import tempfile
from pathlib import Path
from typing import Iterable

from .model import Program, Puzzle

csv.field_size_limit(2**31 - 1)
MAX_PROGRAM_CELL_BYTES = 131_072


class CsvFormatError(ValueError):
    """Raised when a competition CSV is missing required fields or has duplicate IDs."""


class MissingProgramColumnsError(CsvFormatError):
    """Raised when a CSV is not a submission-shaped program file."""


def load_puzzles(path: Path) -> dict[str, Puzzle]:
    puzzles: dict[str, Puzzle] = {}
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        required = {"id", "starting_values", "targets", "value_limit", "registers"}
        if not required.issubset(reader.fieldnames or []):
            raise CsvFormatError(f"{path}: missing puzzle columns {sorted(required - set(reader.fieldnames or []))}")
        for row in reader:
            puzzle_id = row["id"]
            if puzzle_id in puzzles:
                raise CsvFormatError(f"{path}: duplicate puzzle ID {puzzle_id!r}")
            try:
                puzzles[puzzle_id] = Puzzle(
                    id=puzzle_id,
                    starting_values=tuple(json.loads(row["starting_values"])),
                    targets=tuple(json.loads(row["targets"])),
                    value_limit=int(row["value_limit"]),
                    registers=int(row["registers"]),
                )
            except (TypeError, ValueError, json.JSONDecodeError) as exc:
                raise CsvFormatError(f"{path}: invalid puzzle row {puzzle_id!r}: {exc}") from exc
    return puzzles


def _load_programs_from_handle(handle: object, source: Path | str) -> dict[str, Program]:
    programs: dict[str, Program] = {}
    reader = csv.DictReader(handle)
    if not {"id", "program"}.issubset(reader.fieldnames or []):
        raise MissingProgramColumnsError(f"{source}: expected id and program columns")
    for row in reader:
        program_id = row["id"]
        if program_id in programs:
            raise CsvFormatError(f"{source}: duplicate puzzle ID {program_id!r}")
        try:
            programs[program_id] = json.loads(row["program"])
        except (TypeError, json.JSONDecodeError) as exc:
            raise CsvFormatError(f"{source}: invalid program JSON for {program_id!r}: {exc}") from exc
    return programs


def load_programs(path: Path) -> dict[str, Program]:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return _load_programs_from_handle(handle, path)


def load_programs_bytes(content: bytes, source: Path | str) -> dict[str, Program]:
    with io.BytesIO(content) as raw:
        with io.TextIOWrapper(raw, encoding="utf-8-sig", newline="") as handle:
            return _load_programs_from_handle(handle, source)


def write_submission(path: Path, puzzle_ids: Iterable[str], programs: dict[str, Program]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", newline="", encoding="utf-8") as handle:
            writer = csv.writer(handle, lineterminator="\n")
            writer.writerow(("id", "program"))
            for puzzle_id in puzzle_ids:
                encoded_program = json.dumps(programs[puzzle_id], separators=(",", ":"))
                if len(encoded_program.encode("utf-8")) > MAX_PROGRAM_CELL_BYTES:
                    raise ValueError(f"{puzzle_id}: serialized program exceeds {MAX_PROGRAM_CELL_BYTES} bytes")
                writer.writerow((puzzle_id, encoded_program))
        Path(temp_name).replace(path)
    except Exception:
        Path(temp_name).unlink(missing_ok=True)
        raise
