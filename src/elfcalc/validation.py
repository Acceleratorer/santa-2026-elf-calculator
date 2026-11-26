from __future__ import annotations

from .model import Program, Puzzle


class ProgramValidationError(ValueError):
    """Raised when a program breaks the competition's execution rules."""


def validate_program(puzzle: Puzzle, program: object) -> None:
    if not isinstance(program, list):
        raise ProgramValidationError("program must be a list")
    if len(program) > 4096:
        raise ProgramValidationError("program exceeds the 4096 instruction limit")
    if len(puzzle.starting_values) > puzzle.registers:
        raise ProgramValidationError("starting values exceed the register count")

    registers: list[int | None] = [None] * puzzle.registers
    for index, value in enumerate(puzzle.starting_values):
        if type(value) is not int or not 0 < value <= puzzle.value_limit:
            raise ProgramValidationError(f"invalid starting value in register {index}")
        registers[index] = value

    missing = set(puzzle.targets) - set(puzzle.starting_values)
    for step, instruction in enumerate(program):
        if not isinstance(instruction, list) or len(instruction) != 4:
            raise ProgramValidationError(f"step {step}: expected [operator, left, right, destination]")
        operator, left, right, destination = instruction
        if not isinstance(operator, str) or operator not in {"+", "-", "*", "/"}:
            raise ProgramValidationError(f"step {step}: unsupported operator {operator!r}")
        if any(type(register) is not int for register in (left, right, destination)):
            raise ProgramValidationError(f"step {step}: register indexes must be integers")
        if any(not 0 <= register < puzzle.registers for register in (left, right, destination)):
            raise ProgramValidationError(f"step {step}: register index out of range")

        a, b = registers[left], registers[right]
        if a is None or b is None:
            raise ProgramValidationError(f"step {step}: read from an undefined register")
        if operator == "+":
            value = a + b
        elif operator == "-":
            if a <= b:
                raise ProgramValidationError(f"step {step}: subtraction must produce a positive value")
            value = a - b
        elif operator == "*":
            value = a * b
        else:
            if b == 0 or a % b:
                raise ProgramValidationError(f"step {step}: division must be exact")
            value = a // b

        if not 0 < value <= puzzle.value_limit:
            raise ProgramValidationError(f"step {step}: value {value} is outside the allowed range")
        registers[destination] = value
        missing.discard(value)

    if missing:
        raise ProgramValidationError(f"missing {len(missing)} target(s)")
