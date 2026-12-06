#!/usr/bin/env python3
"""Validate the normalized project master CSV using only Python's standard library."""
from __future__ import annotations
import csv
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "data" / "processed" / "projects.csv"
SOURCES = ROOT / "docs" / "SOURCE_REGISTER.csv"
REQUIRED_COLUMNS = [
    "record_id", "year", "fund_name", "series", "category", "title",
    "source_id", "source_file", "verification_status",
]
ALLOWED_STATUS = {"verified", "needs_review", "unverified", "duplicate_candidate"}


def load_csv(path: Path):
    if not path.exists():
        raise FileNotFoundError(f"Missing file: {path.relative_to(ROOT)}")
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None:
            raise ValueError(f"CSV has no header: {path.relative_to(ROOT)}")
        return reader.fieldnames, list(reader)


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []
    try:
        headers, rows = load_csv(PROJECTS)
        source_headers, source_rows = load_csv(SOURCES)
    except Exception as exc:
        print(f"ERROR: {exc}")
        return 1

    for col in REQUIRED_COLUMNS:
        if col not in headers:
            errors.append(f"Missing required column: {col}")

    if errors:
        for item in errors:
            print("ERROR:", item)
        return 1

    known_sources = {r.get("source_id", "").strip() for r in source_rows if r.get("source_id", "").strip()}
    ids = Counter()
    approval_numbers: dict[str, list[int]] = {}

    for line_no, row in enumerate(rows, start=2):
        for field in ("record_id", "year", "fund_name", "series", "category", "title", "source_id", "source_file", "verification_status"):
            if not (row.get(field) or "").strip():
                errors.append(f"Row {line_no}: required value is blank: {field}")
        record_id = (row.get("record_id") or "").strip()
        if record_id:
            ids[record_id] += 1
        year = (row.get("year") or "").strip()
        if year and (not year.isdigit() or not 2023 <= int(year) <= 2026):
            errors.append(f"Row {line_no}: year must be a four-digit year from 2023 to 2026: {year!r}")
        status = (row.get("verification_status") or "").strip()
        if status and status not in ALLOWED_STATUS:
            errors.append(f"Row {line_no}: unsupported verification_status: {status!r}")
        source_id = (row.get("source_id") or "").strip()
        if source_id and source_id not in known_sources:
            errors.append(f"Row {line_no}: source_id not found in SOURCE_REGISTER.csv: {source_id!r}")
        approval = (row.get("approval_number") or "").strip()
        if approval:
            approval_numbers.setdefault(approval, []).append(line_no)
        if status == "verified" and not approval and not (row.get("source_serial") or "").strip():
            warnings.append(f"Row {line_no}: verified record has neither approval_number nor source_serial; check traceability")

    for record_id, count in ids.items():
        if count > 1:
            errors.append(f"Duplicate record_id {record_id!r}: {count} rows")
    for approval, line_numbers in approval_numbers.items():
        if len(line_numbers) > 1:
            warnings.append(f"Duplicate approval_number {approval!r} at CSV rows {line_numbers}; verify whether duplicate source records")

    print(f"Checked {len(rows)} project rows; {len(known_sources)} registered sources.")
    for item in warnings:
        print("WARNING:", item)
    for item in errors:
        print("ERROR:", item)
    if errors:
        print(f"FAILED: {len(errors)} error(s), {len(warnings)} warning(s).")
        return 1
    print(f"PASS: {len(warnings)} warning(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
