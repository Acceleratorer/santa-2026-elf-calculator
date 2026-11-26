import unittest

from elfcalc.model import Puzzle
from elfcalc.validation import ProgramValidationError, validate_program


class ValidateProgramTests(unittest.TestCase):
    def setUp(self):
        self.puzzle = Puzzle("toy", (2, 3), (1, 5, 6), 100, 4)

    def test_accepts_exact_arithmetic_and_observed_targets(self):
        program = [["+", 0, 1, 3], ["-", 1, 0, 2], ["/", 0, 0, 2], ["*", 0, 1, 0]]
        validate_program(self.puzzle, program)

    def test_rejects_nonpositive_subtraction(self):
        with self.assertRaisesRegex(ProgramValidationError, "subtraction"):
            validate_program(self.puzzle, [["-", 0, 1, 2]])

    def test_rejects_inexact_division(self):
        with self.assertRaisesRegex(ProgramValidationError, "exact"):
            validate_program(self.puzzle, [["/", 1, 0, 2]])

    def test_rejects_undefined_register(self):
        with self.assertRaisesRegex(ProgramValidationError, "undefined"):
            validate_program(self.puzzle, [["+", 0, 3, 2]])

    def test_rejects_value_limit_overflow(self):
        small_limit = Puzzle("small", (8, 9), (17,), 16, 4)
        with self.assertRaisesRegex(ProgramValidationError, "outside"):
            validate_program(small_limit, [["+", 0, 1, 2]])

    def test_rejects_missing_target(self):
        with self.assertRaisesRegex(ProgramValidationError, "missing"):
            validate_program(self.puzzle, [["+", 0, 1, 2]])

    def test_rejects_boolean_register_index(self):
        with self.assertRaisesRegex(ProgramValidationError, "integers"):
            validate_program(self.puzzle, [["+", True, 1, 2]])


if __name__ == "__main__":
    unittest.main()
