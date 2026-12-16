# SWYNEX — Deploy Demo (Task 2)

## 1. Project Overview

A simulated local web deployment project developed for the SWYNEX Cloud Computing Internship.

The application validates a supplied synthetic practice dataset, generates a separate working copy, and displays the validated data through a browser-based dashboard.

## 2. Technology Stack

- Python 3
- Python standard library
- HTML, CSS and JavaScript
- CSV and JSON
- Git and GitHub

No third-party Python packages are required.

## 3. Architecture and Workflow

Original practice dataset  
`inputs/practice-data.csv`

↓

Data validation  
`app/validation.py`

↓

Validated working copy  
`outputs/validated-practice-data.csv`

↓

Local Python HTTP server  
`app/server.py`

↓

Browser dashboard and JSON API

The server listens only on `127.0.0.1:8000` and reads from the validated working copy.

## 4. Project Structure

- `app/` — Python server, validation and data preparation scripts
- `app/static/` — Dashboard interface
- `inputs/` — Supplied practice files
- `outputs/` — Validated dataset, processing notes and validation report
- `tests/` — Automated test suite and report generator
- `evidence/` — Dashboard screenshots and validation logs

## 5. Setup and Execution

Requirements: Python 3.9 or later.

Run these commands from the repository root:

### Step 1 — Prepare the data

```bash
python app/prepare_data.py
```

This validates the original dataset and generates a separate working copy. The original file is preserved.

### Step 2 — Run automated tests

```bash
python -m unittest discover -s tests -v
```

### Step 3 — Generate the validation report

```bash
python tests/run_validation.py
```

### Step 4 — Start the demo server

```bash
python app/server.py
```

Open the dashboard:

http://127.0.0.1:8000

The JSON API is available at:

http://127.0.0.1:8000/api/data

Stop the server with `Ctrl+C`.

## 6. Validation

Three test categories with four individual checks are included.

- T01: Normal input — 24 records accepted.
- T02: Empty input and missing required column rejected.
- T03: Constraint violations — unsupported component and negative request values rejected.

The validation report is generated at `outputs/validation-results.csv`.

Execution evidence is available in `evidence/validation-suite.txt`.

## 7. Assumptions and Decisions

- Component values are restricted to `compute`, `storage` and `network`.
- Environment values are restricted to `local` and `preview`.
- Requests and storage_gb must be whole, non-negative numbers.
- Unit_cost must be numeric and non-negative.
- No currency or billing period is inferred for unit_cost.
- Supplied practice data is treated as synthetic.
- Original input files are preserved.
- No missing values are silently imputed.
- The dashboard reads from the validated working copy.

## 8. Limitations

- This is a local sandbox demonstration, not a public cloud deployment.
- No AWS, Azure or GCP resources are provisioned.
- No real authentication, database or object storage service is configured.
- No production performance or availability claims are made.

## 9. Evidence

See the `evidence/` directory for dashboard screenshots, automated test output and validation results.

See `outputs/processing-notes.md` for the original-to-output data workflow.

## 10. Project Status

Local demo implemented and tested.

Synthetic practice data only.

Prepared for SWYNEX Cloud Computing Internship — Task 2.