
# SWYNEX — Deploy Demo (Task 2)

## 1. Project Overview
A simulated web deployment project developed for the SWYNEX Cloud Computing Internship.

The application reads the supplied synthetic practice dataset and displays a browser-based dashboard using a local Python HTTP server.

## 2. Technology Stack
- Python 3
- Python standard library
- HTML, CSS and JavaScript
- CSV and JSON
- Git and GitHub

No third-party Python packages are required.

## 3. Architecture
Browser
   |
   | HTTP - localhost
   v
Python HTTP Server
   |
   | Input validation
   v
CSV Practice Dataset
   |
   v
Dashboard API and Summary

The server listens only on 127.0.0.1:8000.

## 4. Project Structure
- app/ — Python server and validation logic
- app/static/ — Dashboard interface
- inputs/ — Supplied practice files
- outputs/ — Generated validation results
- tests/ — Automated test suite and report generator
- evidence/ — Screenshots and execution logs
- docs/ — Additional project documentation

## 5. Setup and Execution

Requirements: Python 3.9 or later.

From the repository root:

```bash
python app/server.py
```

Open:

http://127.0.0.1:8000

The API is available at:

http://127.0.0.1:8000/api/data

Stop the server with Ctrl+C.

## 6. Validation

Run automated tests:

```bash
python -m unittest discover -s tests -v
```

Generate the validation report:

```bash
python tests/run_validation.py
```

Test scenarios:
- T01: Normal input — 24 records accepted.
- T02: Empty input and missing required column rejected.
- T03: Unsupported component and negative request rejected.

The test suite contains four individual checks across three test categories.

## 7. Assumptions and Decisions
- Component values are restricted to compute, storage and network.
- Environment values are restricted to local and preview.
- Requests and storage_gb must be whole, non-negative numbers.
- Unit_cost must be numeric and non-negative.
- No currency or billing period is inferred for unit_cost.
- Supplied practice data is treated as fictional synthetic data.
- Original input files are preserved.
- Temporary negative-test fixtures are used for validation.
- No credentials, personal data or production services are used.

## 8. Limitations
- This is a local sandbox demonstration, not a public cloud deployment.
- No AWS, Azure or GCP resources are provisioned.
- No real authentication, database or object storage service is configured.
- The dashboard uses a local CSV file as its data source.
- No production performance or availability claims are made.

## 9. Evidence
See evidence/ for dashboard screenshots, automated test output and validation results.

## 10. Project Status
Local demo implemented and tested.
Synthetic practice data only.
Prepared for SWYNEX Cloud Computing Internship — Task 2.
