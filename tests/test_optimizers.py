import unittest

from elfcalc.model import Puzzle
from elfcalc.optimizers import compact_live_register_peepholes, prune_redundant_target_branches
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


class LiveRegisterPeepholeTests(unittest.TestCase):
    def test_drops_dead_work_after_all_targets_are_built(self):
        puzzle = Puzzle("tail", (2, 3), (5,), 100, 4)
        program = [["+", 0, 1, 2], ["*", 0, 1, 3]]

        optimized = compact_live_register_peepholes(puzzle, program)

        self.assertEqual(optimized, program[:1])
        validate_program(puzzle, optimized)

    def test_forwards_a_duplicate_live_value(self):
        puzzle = Puzzle("cse", (2, 3, 5), (8,), 100, 5)
        program = [["+", 0, 1, 3], ["+", 3, 1, 4]]

        optimized = compact_live_register_peepholes(puzzle, program)

        self.assertEqual(optimized, [["+", 2, 1, 4]])
        validate_program(puzzle, optimized)

    def test_replaces_two_steps_with_one_live_register_operation(self):
        puzzle = Puzzle("shortcut", (2, 3, 4, 8), (24,), 100, 6)
        program = [["*", 0, 1, 4], ["*", 4, 2, 5]]

        optimized = compact_live_register_peepholes(puzzle, program)

        self.assertEqual(optimized, [["*", 1, 3, 5]])
        validate_program(puzzle, optimized)


if __name__ == "__main__":
    unittest.main()
