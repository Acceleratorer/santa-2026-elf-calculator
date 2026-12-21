import csv
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from elfcalc.csvio import write_submission
from elfcalc.model import Puzzle
from tools.audit_program_rows import audit_rows
from tools.peephole_optimize import _display_path


class ProgramRowAuditTests(unittest.TestCase):
    def test_records_unreadable_candidate_file_as_skipped(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            puzzles_path = root / "puzzles.csv"
            frontier_path = root / "frontier.csv"
            bank_path = root / "bank.csv"
            puzzle = Puzzle("p", (2, 3), (5,), 100, 4)

            with puzzles_path.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "starting_values", "targets", "value_limit", "registers"))
                writer.writerow(("p", "[2,3]", "[5]", 100, 4))
            write_submission(frontier_path, ("p",), {"p": [["+", 0, 1, 2]]})
            bank_path.write_text("id,program\np,[]\n", encoding="utf-8")

            read_bytes = Path.read_bytes

            def fail_on_candidate(path: Path) -> bytes:
                if path.resolve() == bank_path.resolve():
                    raise PermissionError("candidate is unreadable")
                return read_bytes(path)

            with patch.object(Path, "read_bytes", fail_on_candidate):
                report = audit_rows(
                    puzzles_path,
                    frontier_path,
                    (bank_path,),
                    root / "output.csv",
                    root / "report.json",
                )

            self.assertEqual(report["skipped_files"], [{
                "path": str(bank_path.resolve()),
                "reason": "candidate is unreadable",
            }])
            self.assertTrue(report["valid"])

    def test_displays_external_optimizer_paths_as_absolute(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "output.csv"

            self.assertEqual(_display_path(path), str(path.resolve()))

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
