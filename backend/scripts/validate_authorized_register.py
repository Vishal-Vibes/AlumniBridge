"""Validate a restricted CSV register without exposing row-level data.

This is a validation/preparation tool only. It does not write to PostgreSQL.
Default mode is dry-run. Keep the source and output outside the Git repository.
"""
from __future__ import annotations
import argparse
import csv
import re
import sys
from pathlib import Path

REQUIRED = {"register_number", "full_name", "department_code"}
SCIENTIFIC = re.compile(r"^[+-]?\d+(?:\.\d+)?[eE][+-]?\d+$")

def validate(source: Path):
    errors: list[str] = []
    seen: set[str] = set()
    valid: list[dict[str, str]] = []
    with source.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        headers = set(reader.fieldnames or [])
        missing = REQUIRED - headers
        if missing:
            raise ValueError("Missing required columns: " + ", ".join(sorted(missing)))
        for line, raw in enumerate(reader, start=2):
            row = {key: (raw.get(key) or "").strip() for key in REQUIRED}
            # Never coerce register numbers to int/float: preserve exact text.
            reg = row["register_number"]
            if not reg or SCIENTIFIC.fullmatch(reg):
                errors.append(f"Line {line}: register_number missing or scientific notation; verify against source.")
                continue
            if not row["full_name"] or not row["department_code"]:
                errors.append(f"Line {line}: required field missing.")
                continue
            if reg in seen:
                errors.append(f"Line {line}: duplicate register_number.")
                continue
            seen.add(reg)
            valid.append(row)
    return valid, errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", required=True, type=Path, help="Restricted source CSV outside the repository")
    parser.add_argument("--output", required=True, type=Path, help="Restricted normalized CSV path outside the repository")
    parser.add_argument("--write", action="store_true", help="Write normalized output; default is validation only")
    args = parser.parse_args()
    source, output = args.source.resolve(), args.output.resolve()
    repo = Path(__file__).resolve().parents[2]
    if repo == source or repo in source.parents or repo == output or repo in output.parents:
        print("Refusing source/output paths inside the Git repository.", file=sys.stderr)
        return 2
    if not source.is_file():
        print("Source file not found.")
        return 2
    try:
        rows, errors = validate(source)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"Validation could not run: {exc}")
        return 2
    print(f"Rows accepted for review: {len(rows)}")
    print(f"Validation issues: {len(errors)}")
    for issue in errors:
        print(issue)
    if errors:
        print("No output written. Correct the source against the authoritative register and rerun.")
        return 1
    if not args.write:
        print("Dry run only. Re-run with --write after authorized review.")
        return 0
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["register_number", "full_name", "department_code"])
        writer.writeheader()
        writer.writerows(rows)
    print(f"Validated file written to restricted location: {output}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
