import unittest

from elfcalc.model import Puzzle
from elfcalc.optimizers import prune_redundant_target_branches
from elfcalc.validation import validate_program


class TargetBranchOptimizerTests(unittest.TestCase):
    def test_keeps_shared_target_branch_and_drops_duplicate_work(self):
        puzzle = Puzzle("toy", (2, 3), (5, 8), 100, 6)
        program = [
            ["+", 0, 1, 2],
            ["+", 0, 1, 2],
            ["+", 2, 1, 3],
        ]

        optimized = prune_redundant_target_branches(puzzle, program)

        self.assertEqual(optimized, program[1:])
        validate_program(puzzle, optimized)


if __name__ == "__main__":
    unittest.main()
