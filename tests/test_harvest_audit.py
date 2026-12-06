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
            for path, line_terminator in (
                (frontier, "\n"),
                (candidates / "valid.csv", "\r\n"),
            ):
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle, lineterminator=line_terminator)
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
            programs = (
                (frontier, "[[\"+\", 0, 1, 2]]", "\n"),
                (candidates / "valid.csv", '[["+",0,1,2]]', "\r\n"),
            )
            for path, program, line_terminator in programs:
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle, lineterminator=line_terminator)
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

    def test_rejects_incomplete_portfolios(self):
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
                writer.writerow(("q", "[2,3]", "[5]", 20, 4))
            program = '[["+",0,1,2]]'
            with frontier.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", program))
                writer.writerow(("q", program))
            with (candidates / "partial.csv").open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", program))

            report = audit(puzzles, frontier, (candidates,), root / "out.csv", root / "report.json")

            self.assertEqual(report["candidate_files_unique"], 0)
            self.assertEqual(report["strict_row_updates"], 0)

    def test_validates_tied_rows_before_improvement_filter(self):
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
            valid = '[["+",0,1,2]]'
            invalid = '[["-",0,1,2]]'
            for path, program in ((frontier, valid), (candidates / "invalid.csv", invalid)):
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(("id", "program"))
                    writer.writerow(("p", program))

            report = audit(puzzles, frontier, (candidates,), root / "out.csv", root / "report.json")

            self.assertEqual(report["invalid_candidate_rows"], 1)
            self.assertEqual(report["strict_row_updates"], 0)
            self.assertEqual(len(report["candidate_artifacts"]), 1)

    def test_skips_unparseable_program_json_before_counting(self):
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
            valid = '[["+",0,1,2]]'
            for path, program in ((frontier, valid), (candidates / "invalid-json.csv", "not-json")):
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle)
                    writer.writerow(("id", "program"))
                    writer.writerow(("p", program))

            report = audit(puzzles, frontier, (candidates,), root / "out.csv", root / "report.json")

            self.assertEqual(report["candidate_files_unique"], 0)
            self.assertEqual(report["skipped_file_count"], 1)
            self.assertIn("invalid program JSON", report["skipped_files"][0]["reason"])

    def test_skips_missing_program_cells_before_counting(self):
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
            with frontier.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", '[["+",0,1,2]]'))
            with (candidates / "partial.csv").open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p",))

            report = audit(puzzles, frontier, (candidates,), root / "out.csv", root / "report.json")

            self.assertEqual(report["candidate_files_unique"], 0)
            self.assertEqual(report["skipped_file_count"], 1)
            self.assertIn("invalid program JSON", report["skipped_files"][0]["reason"])

    def test_records_unreadable_candidate_bytes_as_skipped(self):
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
            with frontier.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "program"))
                writer.writerow(("p", '[["+",0,1,2]]'))
            (candidates / "invalid-utf8.csv").write_bytes(b"id,program\np,\xff\n")

            report = audit(puzzles, frontier, (candidates,), root / "out.csv", root / "report.json")

            self.assertEqual(report["candidate_files_unique"], 0)
            self.assertEqual(report["skipped_file_count"], 1)
            self.assertIn("codec", report["skipped_files"][0]["reason"])

    def test_does_not_count_previous_output_when_rerunning(self):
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
            programs = (
                (frontier, "[[\"+\", 0, 1, 2]]", "\n"),
                (candidates / "valid.csv", '[["+",0,1,2]]', "\r\n"),
            )
            for path, program, line_terminator in programs:
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle, lineterminator=line_terminator)
                    writer.writerow(("id", "program"))
                    writer.writerow(("p", program))

            output = candidates / "out.csv"
            first = audit(puzzles, frontier, (candidates,), output, root / "first.json")
            second = audit(puzzles, frontier, (candidates,), output, root / "second.json")

            self.assertEqual(first["candidate_files_unique"], 1)
            self.assertEqual(second["candidate_files_unique"], 1)
            self.assertNotIn(str(output), [item["path"] for item in second["candidate_artifacts"]])

    def test_does_not_count_frontier_when_root_contains_frontier(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            puzzles = root / "puzzles.csv"
            candidates = root / "candidates"
            candidates.mkdir()
            with puzzles.open("w", newline="", encoding="utf-8") as handle:
                writer = csv.writer(handle)
                writer.writerow(("id", "starting_values", "targets", "value_limit", "registers"))
                writer.writerow(("p", "[2,3]", "[5]", 20, 4))
            program = '[["+",0,1,2]]'
            for path, line_terminator in (
                (candidates / "frontier.csv", "\n"),
                (candidates / "candidate.csv", "\r\n"),
            ):
                with path.open("w", newline="", encoding="utf-8") as handle:
                    writer = csv.writer(handle, lineterminator=line_terminator)
                    writer.writerow(("id", "program"))
                    writer.writerow(("p", program))
            (candidates / "frontier-copy.csv").write_bytes(
                (candidates / "frontier.csv").read_bytes()
            )

            report = audit(
                puzzles,
                candidates / "frontier.csv",
                (candidates,),
                root / "out.csv",
                root / "report.json",
            )

            self.assertEqual(report["candidate_files_unique"], 1)


if __name__ == "__main__":
    unittest.main()
