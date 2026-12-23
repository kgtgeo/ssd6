import argparse
import csv
from pathlib import Path
from typing import TextIO


def summarize_sessions(source: TextIO) -> dict[str, int]:
    reader = csv.reader(source, strict=True)
    if next(reader, None) != ["subject", "minutes"]:
        raise ValueError("expected the CSV header subject,minutes")

    totals: dict[str, int] = {}
    for row_number, row in enumerate(reader, start=2):
        if not row:
            continue
        if len(row) != 2 or not row[0].strip():
            raise ValueError(f"row {row_number} must have a subject and minutes")
        subject = row[0].strip()
        try:
            minutes = int(row[1])
        except ValueError:
            raise ValueError(f"row {row_number} must have whole-number minutes") from None
        if minutes <= 0:
            raise ValueError(f"row {row_number} must have positive minutes")
        totals[subject] = totals.get(subject, 0) + minutes
    return totals


def main() -> None:
    parser = argparse.ArgumentParser(description="Total study minutes by subject.")
    parser.add_argument("csv_file", type=Path, help="CSV with subject and minutes columns")
    args = parser.parse_args()

    try:
        with args.csv_file.open(encoding="utf-8-sig", newline="") as source:
            totals = summarize_sessions(source)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    for subject, minutes in sorted(totals.items()):
        print(f"{subject}: {minutes} min")
    print(f"Total: {sum(totals.values())} min")


if __name__ == "__main__":
    main()
