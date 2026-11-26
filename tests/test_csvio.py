import tempfile
import unittest
from pathlib import Path

from elfcalc.csvio import load_programs, write_submission


class CsvIoTests(unittest.TestCase):
    def test_submission_round_trip(self):
        program = [["+", 0, 1, 2]]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "submission.csv"
            write_submission(path, ["puzzle-1"], {"puzzle-1": program})
            self.assertEqual(load_programs(path), {"puzzle-1": program})

    def test_oversized_program_cell_is_rejected_without_leaving_output(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "submission.csv"
            programs = {"puzzle-1": [["x" * 131_072, 0, 0, 0]]}
            with self.assertRaisesRegex(ValueError, "exceeds 131072 bytes"):
                write_submission(path, ["puzzle-1"], programs)
            self.assertFalse(path.exists())


if __name__ == "__main__":
    unittest.main()
