import csv
import json
import tempfile
import unittest
from pathlib import Path

from tools.harvest_audit import audit


class HarvestAuditTests(unittest.TestCase):
    def test_accepts_complete_csv_without_trailing_blank_line(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            puzzles = root / "puzzles.csv"
            frontier = root / "frontier.csv"
            candidates = root / "candidates"
            candidates.mkdir()
            with puzzles.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle, lineterminator="\n")
                writer.writerow(("id", "starting_values", "targets", "value_limit", "registers"))
                writer.writerow(("p", "[2,3]", "[5]", 20, 4))
            program = '[["+",0,1,2]]'
            for path in (frontier, candidates / "valid.csv"):
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle, lineterminator="\n")
                    writer.writerow(("id", "program"))
                    writer.writerow(("p", program))

            report = audit(
                puzzles,
                frontier,
                (candidates,),
                root / "out.csv",
                root / "report.json",
            )

            self.assertEqual(report["candidate_files_unique"], 1)
            self.assertEqual(report["skipped_file_count"], 0)
            self.assertTrue(report["valid"])

    def test_skips_duplicate_id_bank_files_and_keeps_frontier_valid(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            puzzles = root / "puzzles.csv"
            frontier = root / "frontier.csv"
            candidates = root / "candidates"
            candidates.mkdir()
            with puzzles.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "starting_values", "targets", "value_limit", "registers"))
                writer.writerow(("p", "[2,3]", "[5]", 20, 4))
            program = '[["+",0,1,2]]'
            for path in (frontier, candidates / "valid.csv"):
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(("id", "program"))
                    writer.writerow(("p", program))
            with (candidates / "bank.csv").open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", program))
                writer.writerow(("p", program))

            output = root / "out.csv"
            report_path = root / "report.json"
            report = audit(puzzles, frontier, (candidates,), output, report_path)

            self.assertTrue(report["valid"])
            self.assertEqual(report["strict_row_updates"], 0)
            self.assertEqual(report["skipped_file_count"], 1)
            self.assertEqual(json.loads(report_path.read_text())["score"], 1)


if __name__ == "__main__":
    unittest.main()
