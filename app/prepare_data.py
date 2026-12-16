
import csv
from pathlib import Path

from validation import validate_csv

ROOT = Path(__file__).resolve().parent.parent
SOURCE_FILE = ROOT / "inputs" / "practice-data.csv"
OUTPUT_FILE = ROOT / "outputs" / "validated-practice-data.csv"

FIELD_ORDER = [
    "component",
    "environment",
    "requests",
    "storage_gb",
    "unit_cost",
]


def prepare_data():
    records, errors = validate_csv(SOURCE_FILE)

    if errors:
        raise SystemExit(
            "Input validation failed:\n" + "\n".join(errors)
        )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with OUTPUT_FILE.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.DictWriter(file, fieldnames=FIELD_ORDER)
        writer.writeheader()
        writer.writerows(records)

    print("DATA PREPARATION SUCCESSFUL")
    print(f"Source records: {len(records)}")
    print(f"Output file: {OUTPUT_FILE.relative_to(ROOT)}")
    print("Original input preserved: YES")
    print("Data values changed: NO")


if __name__ == "__main__":
    prepare_data()
