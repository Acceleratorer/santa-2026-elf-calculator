import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from elfcalc.csvio import write_submission
from elfcalc.model import Puzzle
from elfcalc.portfolio import Candidate, select_shortest_valid, select_shortest_valid_files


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

    def test_selects_shortest_valid_programs_from_files(self):
        puzzles = {"p": Puzzle("p", (2, 3), (5,), 20, 4)}
        program = [["+", 0, 1, 2]]
        with TemporaryDirectory() as temp_dir:
            first = Path(temp_dir) / "first.csv"
            tie = Path(temp_dir) / "tie.csv"
            invalid = Path(temp_dir) / "invalid.csv"
            write_submission(first, puzzles, {"p": program})
            write_submission(tie, puzzles, {"p": program})
            write_submission(invalid, puzzles, {"p": [["/", 0, 1, 2]]})

            selected, counts = select_shortest_valid_files(puzzles, [first, tie, invalid])

        self.assertEqual(selected, {"p": program})
        self.assertEqual(counts[str(first)], 1)
        self.assertNotIn(str(tie), counts)
        self.assertNotIn(str(invalid), counts)


if __name__ == "__main__":
    unittest.main()
