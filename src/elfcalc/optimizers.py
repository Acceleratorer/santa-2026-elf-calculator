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


def compact_live_register_peepholes(puzzle: Puzzle, program: Program) -> Program:
    """Remove dead work, repeated live values, and exact two-step detours."""
    validate_program(puzzle, program)
    optimized = [instruction.copy() for instruction in program]
    if not optimized:
        return optimized

    def trace(current: Program):
        registers: list[int | None] = [None] * puzzle.registers
        definitions: list[int | None] = [None] * puzzle.registers
        for index, value in enumerate(puzzle.starting_values):
            registers[index] = value
        missing = set(puzzle.targets) - set(puzzle.starting_values)
        snapshots: list[tuple[int | None, ...]] = []
        values: list[int] = []
        dependencies: list[tuple[int | None, int | None]] = []
        roots: set[int] = set()

        if not missing:
            return snapshots, values, dependencies, roots, 0

        cut_length = len(current)
        for index, (operator, left, right, destination) in enumerate(current):
            snapshots.append(tuple(registers))
            dependencies.append((definitions[left], definitions[right]))
            a, b = registers[left], registers[right]
            if operator == "+":
                value = a + b
            elif operator == "-":
                value = a - b
            elif operator == "*":
                value = a * b
            else:
                value = a // b
            values.append(value)
            registers[destination] = value
            definitions[destination] = index
            if value in missing:
                missing.remove(value)
                roots.add(index)
            if not missing:
                cut_length = index + 1
                break
        return snapshots, values, dependencies, roots, cut_length

    snapshots, values, dependencies, roots, cut_length = trace(optimized)
    optimized = optimized[:cut_length]
    if roots:
        live = set(roots)
        stack = sorted(roots, reverse=True)
        while stack:
            index = stack.pop()
            for definition in dependencies[index]:
                if definition is not None and definition not in live:
                    live.add(definition)
                    stack.append(definition)
        candidate = [instruction for index, instruction in enumerate(optimized) if index in live]
        try:
            validate_program(puzzle, candidate)
        except ValueError:
            pass
        else:
            optimized = candidate

    def shortcuts(registers: tuple[int | None, ...], value: int, destination: int):
        by_value: dict[int, int] = {}
        for register, existing in enumerate(registers):
            if existing is not None:
                by_value.setdefault(existing, register)

        found: set[tuple[str, int, int, int]] = set()
        for existing, left in by_value.items():
            other = value - existing
            if other in by_value:
                found.add(("+", left, by_value[other], destination))
            other = existing - value
            if other > 0 and other in by_value:
                found.add(("-", left, by_value[other], destination))
            if existing and value % existing == 0 and value // existing in by_value:
                found.add(("*", left, by_value[value // existing], destination))
            if value and existing % value == 0 and existing // value in by_value:
                found.add(("/", left, by_value[existing // value], destination))
        return sorted(found)

    while True:
        snapshots, values, _, _, cut_length = trace(optimized)
        if cut_length < len(optimized):
            optimized = optimized[:cut_length]
            continue

        changed = False
        for index, (_, _, _, destination) in enumerate(optimized):
            snapshot = snapshots[index]
            for reusable, value in enumerate(snapshot):
                if reusable == destination or value != values[index]:
                    continue
                end = len(optimized)
                for later in range(index + 1, len(optimized)):
                    if optimized[later][3] == destination:
                        end = later + 1
                        break
                uses = [
                    later
                    for later in range(index + 1, end)
                    if destination in optimized[later][1:3]
                ]
                last_use = max(uses, default=-1)
                if any(optimized[later][3] == reusable for later in range(index + 1, last_use)):
                    continue
                candidate = [instruction.copy() for instruction in optimized]
                for later in uses:
                    if candidate[later][1] == destination:
                        candidate[later][1] = reusable
                    if candidate[later][2] == destination:
                        candidate[later][2] = reusable
                candidate.pop(index)
                try:
                    validate_program(puzzle, candidate)
                except ValueError:
                    continue
                optimized = candidate
                changed = True
                break
            if changed:
                break
        if changed:
            continue

        snapshots, values, _, _, _ = trace(optimized)
        for index in range(len(optimized) - 1):
            destination = optimized[index + 1][3]
            for instruction in shortcuts(snapshots[index], values[index + 1], destination):
                candidate = [
                    *[step.copy() for step in optimized[:index]],
                    list(instruction),
                    *[step.copy() for step in optimized[index + 2 :]],
                ]
                try:
                    validate_program(puzzle, candidate)
                except ValueError:
                    continue
                optimized = candidate
                changed = True
                break
            if changed:
                break
        if not changed:
            validate_program(puzzle, optimized)
            return optimized
