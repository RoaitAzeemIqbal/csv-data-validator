# CSV Data Validation & Quality Checker

A lightweight Python command-line utility that validates structured CSV files against schema rules, flags malformed records, exports clean datasets, and generates an audit log.

## Features
- **Schema Verification:** Validates exact column headers before processing.
- **Field-Level Checks:** Verifies required identifiers, email syntax, ISO date formats (`YYYY-MM-DD`), positive integer quantities, and numeric pricing.
- **Automated Reporting:** Separates valid records into a clean CSV file and logs row-level errors into a plain-text audit report.
- **Zero External Dependencies:** Built using Python standard libraries (`csv`, `re`, `datetime`, `os`).

## Project Structure
```text
csv-data-validator/
├── data/
│   └── sample_orders.csv
├── src/
│   └── validator.py
├── output/
└── README.md
