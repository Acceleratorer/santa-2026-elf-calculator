import unittest

from elfcalc.model import Puzzle
from elfcalc.portfolio import Candidate, select_shortest_valid


class PortfolioTests(unittest.TestCase):
    def test_selects_shortest_valid_program_and_keeps_first_on_ties(self):
        puzzles = {"p": Puzzle("p", (2, 3), (5,), 20, 4)}
        candidates = [
            Candidate("first", {"p": [["+", 0, 1, 2]]}),
            Candidate("short", {"p": [["+", 0, 1, 2], ["+", 2, 2, 3]]}),
            Candidate("invalid", {"p": [["/", 0, 1, 2]]}),
        ]
        programs, counts = select_shortest_valid(puzzles, candidates)
        self.assertEqual(programs["p"], [["+", 0, 1, 2]])
        self.assertEqual(counts["first"], 1)

    def test_fails_when_no_candidate_covers_a_puzzle(self):
        puzzles = {"p": Puzzle("p", (2,), (3,), 20, 4)}
        with self.assertRaisesRegex(ValueError, "no valid program"):
            select_shortest_valid(puzzles, [Candidate("empty", {})])


if __name__ == "__main__":
    unittest.main()
