import csv
import os
import re
from datetime import datetime

EXPECTED_HEADERS = ["order_id", "customer_email", "order_date", "quantity", "unit_price"]
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def validate_date(date_str: str) -> bool:
    try:
        datetime.strptime(date_str.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_row(row: dict, row_num: int) -> list[str]:
    errors = []

    if not row.get("order_id", "").strip():
        errors.append(f"Row {row_num}: Missing order_id")

    email = row.get("customer_email", "").strip()
    if not EMAIL_PATTERN.match(email):
        errors.append(f"Row {row_num}: Invalid email '{email}'")

    order_date = row.get("order_date", "").strip()
    if not validate_date(order_date):
        errors.append(f"Row {row_num}: Invalid date '{order_date}' (expected YYYY-MM-DD)")

    try:
        qty = int(row.get("quantity", "").strip())
        if qty <= 0:
            errors.append(f"Row {row_num}: Quantity must be positive (got {qty})")
    except ValueError:
        errors.append(f"Row {row_num}: Non-integer quantity '{row.get('quantity')}'")

    try:
        price = float(row.get("unit_price", "").strip())
        if price < 0:
            errors.append(f"Row {row_num}: Negative unit_price ({price})")
    except ValueError:
        errors.append(f"Row {row_num}: Invalid numeric unit_price '{row.get('unit_price')}'")

    return errors


def process_csv(input_path: str, clean_output_path: str, report_output_path: str) -> None:
    os.makedirs(os.path.dirname(clean_output_path), exist_ok=True)
    valid_rows = []
    all_errors = []
    total_rows = 0

    with open(input_path, mode="r", encoding="utf-8", newline="") as infile:
        reader = csv.DictReader(infile)
        if reader.fieldnames != EXPECTED_HEADERS:
            raise ValueError(f"Header mismatch. Expected {EXPECTED_HEADERS}, got {reader.fieldnames}")

        for idx, row in enumerate(reader, start=2):
            total_rows += 1
            row_errors = validate_row(row, idx)
            if row_errors:
                all_errors.extend(row_errors)
            else:
                valid_rows.append(row)

    with open(clean_output_path, mode="w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=EXPECTED_HEADERS)
        writer.writeheader()
        writer.writerows(valid_rows)

    with open(report_output_path, mode="w", encoding="utf-8") as report:
        report.write("CSV DATA VALIDATION REPORT\n")
        report.write("=" * 30 + "\n")
        report.write(f"Total records processed : {total_rows}\n")
        report.write(f"Valid records exported  : {len(valid_rows)}\n")
        report.write(f"Invalid records flagged : {total_rows - len(valid_rows)}\n\n")
        report.write("Detailed Errors:\n")
        for err in all_errors:
            report.write(f"- {err}\n")

    print(f"Processed {total_rows} rows: {len(valid_rows)} valid, {total_rows - len(valid_rows)} invalid.")
    print(f"Report saved to: {report_output_path}")


if __name__ == "__main__":
    process_csv(
        input_path="data/sample_orders.csv",
        clean_output_path="output/cleaned_orders.csv",
        report_output_path="output/validation_report.txt",
    )
