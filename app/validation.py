
import csv
from pathlib import Path

REQUIRED_FIELDS = {
    "component",
    "environment",
    "requests",
    "storage_gb",
    "unit_cost",
}

ALLOWED_COMPONENTS = {"compute", "storage", "network"}
ALLOWED_ENVIRONMENTS = {"local", "preview"}


def validate_csv(file_path):
    """Validate a CSV file against documented project assumptions."""
    path = Path(file_path)

    if not path.is_file():
        return [], ["Input file does not exist."]

    try:
        with path.open("r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                return [], ["Input has no CSV header."]

            missing = REQUIRED_FIELDS - set(reader.fieldnames)

            if missing:
                return [], [
                    "Missing required columns: " + ", ".join(sorted(missing))
                ]

            records = list(reader)

    except (OSError, csv.Error) as error:
        return [], [f"Unable to read CSV: {error}"]

    if not records:
        return [], ["Input contains no data rows."]

    errors = []

    for row_number, row in enumerate(records, start=2):
        component = row["component"].strip()
        environment = row["environment"].strip()

        if component not in ALLOWED_COMPONENTS:
            errors.append(
                f"Row {row_number}: unsupported component '{component}'."
            )

        if environment not in ALLOWED_ENVIRONMENTS:
            errors.append(
                f"Row {row_number}: unsupported environment '{environment}'."
            )

        for field in ("requests", "storage_gb"):
            try:
                value = float(row[field])
                if not value.is_integer():
                    errors.append(
                        f"Row {row_number}: '{field}' must be a whole number."
                    )
                elif value < 0:
                    errors.append(
                        f"Row {row_number}: '{field}' must be non-negative."
                    )
            except (ValueError, TypeError):
                errors.append(
                    f"Row {row_number}: '{field}' must be numeric."
                )

        try:
            cost = float(row["unit_cost"])
            if cost < 0:
                errors.append(
                    f"Row {row_number}: 'unit_cost' must be non-negative."
                )
        except (ValueError, TypeError):
            errors.append(
                f"Row {row_number}: 'unit_cost' must be numeric."
            )

    return records, errors
