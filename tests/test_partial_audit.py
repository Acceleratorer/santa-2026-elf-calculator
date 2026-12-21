import csv
import json
import tempfile
import unittest
from pathlib import Path

from elfcalc.csvio import write_submission
from elfcalc.model import Puzzle
from tools.audit_program_rows import audit_rows


class ProgramRowAuditTests(unittest.TestCase):
    def test_checks_duplicate_id_rows_and_keeps_only_exact_shorter_programs(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            puzzles_path = root / "puzzles.csv"
            frontier_path = root / "frontier.csv"
            bank_path = root / "bank.csv"
            output_path = root / "output.csv"
            report_path = root / "report.json"
            puzzle = Puzzle("p", (2, 3), (5, 8), 100, 5)

            with puzzles_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "starting_values", "targets", "value_limit", "registers"))
                writer.writerow(("p", "[2,3]", "[5,8]", 100, 5))
            write_submission(
                frontier_path,
                ("p",),
                {"p": [["+", 0, 1, 2], ["+", 0, 0, 3], ["+", 2, 1, 4]]},
            )
            with bank_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", json.dumps([["+", 0, 0, 2]])))
                writer.writerow(("p", json.dumps([["+", 0, 1, 2], ["+", 2, 1, 4]])))

            report = audit_rows(
                puzzles_path,
                frontier_path,
                (bank_path,),
                output_path,
                report_path,
            )

            self.assertEqual(report["rows_scanned"], 2)
            self.assertEqual(report["invalid_shorter_rows"], 1)
            self.assertEqual(report["strict_row_updates"], 1)
            self.assertEqual(report["score"], 2)
            self.assertTrue(report["valid"])

    def test_compacts_bank_rows_before_comparing(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            puzzles_path = root / "puzzles.csv"
            frontier_path = root / "frontier.csv"
            bank_path = root / "bank.csv"
            puzzle = Puzzle("p", (2, 3, 4, 8), (24,), 100, 6)
            original = [["*", 0, 1, 4], ["*", 4, 2, 5]]

            with puzzles_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "starting_values", "targets", "value_limit", "registers"))
                writer.writerow(("p", "[2,3,4,8]", "[24]", 100, 6))
            write_submission(frontier_path, ("p",), {"p": original})
            with bank_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", json.dumps(original)))

            report = audit_rows(
                puzzles_path,
                frontier_path,
                (bank_path,),
                root / "output.csv",
                root / "report.json",
                compact=True,
            )

            self.assertEqual(report["rows_shortened_by_compactor"], 1)
            self.assertEqual(report["strict_row_updates"], 1)
            self.assertEqual(report["score"], 1)


if __name__ == "__main__":
    unittest.main()
