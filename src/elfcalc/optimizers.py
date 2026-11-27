from __future__ import annotations

from .model import Program, Puzzle
from .validation import validate_program


def prune_redundant_target_branches(puzzle: Puzzle, program: Program) -> Program:
    """Keep a low-cost subset of the program that still produces every target."""
    validate_program(puzzle, program)
    required = set(puzzle.targets) - set(puzzle.starting_values)
    if not required:
        return []

    last_writer: list[int | None] = [None] * puzzle.registers
    registers: list[int | None] = [None] * puzzle.registers
    for index, value in enumerate(puzzle.starting_values):
        registers[index] = value

    dependencies: list[set[int]] = []
    outputs: list[int] = []
    roots: dict[int, list[int]] = {target: [] for target in required}
    for index, (operator, left, right, destination) in enumerate(program):
        dependencies.append(
            {writer for writer in (last_writer[left], last_writer[right]) if writer is not None}
        )
        a, b = registers[left], registers[right]
        if operator == "+":
            value = a + b
        elif operator == "-":
            value = a - b
        elif operator == "*":
            value = a * b
        else:
            value = a // b
        outputs.append(value)
        if value in roots:
            roots[value].append(index)
        last_writer[destination] = index
        registers[destination] = value

    closures: dict[int, set[int]] = {}

    def ancestors(root: int) -> set[int]:
        if root not in closures:
            found: set[int] = set()
            stack = [root]
            while stack:
                current = stack.pop()
                if current not in found:
                    found.add(current)
                    stack.extend(dependencies[current] - found)
            closures[root] = found
        return closures[root]

    selected: set[int] = set()
    uncovered = set(required)
    while uncovered:
        choice: tuple[tuple[float, int, int, int, int], set[int], set[int]] | None = None
        for target in sorted(uncovered):
            for root in roots[target]:
                branch = ancestors(root)
                covered = {outputs[index] for index in branch} & uncovered
                added = len(branch - selected)
                if not covered:
                    continue
                rank = (len(covered) / max(1, added), len(covered), -added, -root, -target)
                if choice is None or rank > choice[0]:
                    choice = (rank, branch, covered)
        if choice is None:
            return program
        _, branch, covered = choice
        selected.update(branch)
        uncovered.difference_update(covered)

    candidate = [instruction for index, instruction in enumerate(program) if index in selected]
    if len(candidate) >= len(program):
        return program
    validate_program(puzzle, candidate)
    return candidate
