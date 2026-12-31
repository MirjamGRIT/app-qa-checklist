"""Offline checks for synthetic B2B lead exports. No external dependencies."""
import argparse
import csv
import sys
from pathlib import Path


def check(path, countries):
    issues = []
    seen = {}
    count = 0
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        delimiter = ";" if ";" in stream.readline() else ","
        stream.seek(0)
        reader = csv.DictReader(stream, delimiter=delimiter, strict=True)
        fields = reader.fieldnames or []
        required = {"company", "domain", "country"}
        if not required.issubset(fields) or len(set(fields)) != len(fields):
            raise ValueError("Expected unique headers including company,domain,country")
        for row in reader:
            count += 1
            number = reader.line_num
            if None in row or None in row.values():
                issues.append((number, "column count mismatch"))
                continue
            for key in sorted(required):
                if not row[key].strip():
                    issues.append((number, "missing " + key))
            country = row["country"].strip().upper()
            if country and country not in countries:
                issues.append((number, "country outside selection"))
            domain = row["domain"].strip().lower().rstrip(".").removeprefix("www.")
            if domain:
                if domain in seen:
                    issues.append((number, f"possible duplicate of line {seen[domain]}"))
                else:
                    seen[domain] = number
    if not count:
        raise ValueError("No data rows")
    return count, issues


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file")
    parser.add_argument("--countries", nargs="+", default=["CH", "AT", "DE"])
    args = parser.parse_args()
    try:
        count, issues = check(args.csv_file, {s.upper() for s in args.countries})
    except (OSError, ValueError, csv.Error) as error:
        print(f"Input error: {error}", file=sys.stderr)
        return 2
    print(f"Rows: {count} | Findings: {len(issues)}")
    for line, message in issues:
        print(f"Line {line}: {message}")
    return int(bool(issues))


if __name__ == "__main__":
    sys.exit(main())
