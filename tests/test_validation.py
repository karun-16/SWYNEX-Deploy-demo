
import csv
import tempfile
import unittest
from pathlib import Path

from app.validation import validate_csv

ROOT = Path(__file__).resolve().parents[1]
PRACTICE_DATA = ROOT / "inputs" / "practice-data.csv"


class TestDemoValidation(unittest.TestCase):

    def test_T01_normal_input(self):
        records, errors = validate_csv(PRACTICE_DATA)

        self.assertEqual(len(records), 24)
        self.assertEqual(errors, [])

    def test_T02_empty_input(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "empty.csv"

            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "component", "environment", "requests",
                    "storage_gb", "unit_cost"
                ])

            records, errors = validate_csv(path)

        self.assertEqual(records, [])
        self.assertIn("Input contains no data rows.", errors)

    def test_T02_missing_column(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "missing-column.csv"

            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "component", "environment", "requests", "storage_gb"
                ])
                writer.writerow(["storage", "local", 100, 5])

            records, errors = validate_csv(path)

        self.assertEqual(records, [])
        self.assertIn(
            "Missing required columns: unit_cost",
            errors
        )

    def test_T03_constraint_violation(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "invalid.csv"

            with path.open("w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    "component", "environment", "requests",
                    "storage_gb", "unit_cost"
                ])
                writer.writerow([
                    "database", "local", -10, 5, 20
                ])

            records, errors = validate_csv(path)

        self.assertTrue(any("unsupported component" in e for e in errors))
        self.assertTrue(any("'requests' must be non-negative" in e for e in errors))


if __name__ == "__main__":
    unittest.main(verbosity=2)
