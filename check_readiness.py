"""Flag items that need attention before a product launch."""

import argparse
import csv
from datetime import date
from pathlib import Path


REQUIRED_COLUMNS = {"task", "owner", "due_date", "status"}
VALID_STATUSES = {"not started", "in progress", "blocked", "done"}


def review_checklist(path, as_of):
    items = []
    with path.open(encoding="utf-8-sig", newline="") as checklist:
        reader = csv.DictReader(checklist, strict=True)
        headers = reader.fieldnames or []
        missing = REQUIRED_COLUMNS.difference(headers)
        if missing:
            raise ValueError(f"Missing columns: {', '.join(sorted(missing))}")
        if len(headers) != len(set(headers)):
            raise ValueError("Column names must be unique.")

        for row in reader:
            if None in row or any(row[column] is None for column in REQUIRED_COLUMNS):
                raise ValueError(f"Line {reader.line_num}: wrong number of fields.")

            task = row["task"].strip()
            owner = row["owner"].strip()
            status = row["status"].strip().lower()
            if not task:
                raise ValueError(f"Line {reader.line_num}: task is required.")
            if status not in VALID_STATUSES:
                raise ValueError(f"Line {reader.line_num}: invalid status {status!r}.")
            try:
                due_date = date.fromisoformat(row["due_date"].strip())
            except ValueError as error:
                raise ValueError(
                    f"Line {reader.line_num}: due_date must be a valid YYYY-MM-DD date."
                ) from error

            issues = []
            if status == "blocked":
                issues.append("BLOCKED")
            if status != "done" and due_date < as_of:
                issues.append(f"OVERDUE (due {due_date})")
            if status != "done" and not owner:
                issues.append("MISSING OWNER")
            items.append((task, issues))

    if not items:
        raise ValueError("Checklist must contain at least one task.")
    return items


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("checklist", type=Path, help="Path to the launch checklist CSV")
    parser.add_argument(
        "--as-of", type=date.fromisoformat, default=date.today(),
        help="Review date in YYYY-MM-DD format (defaults to today)",
    )
    args = parser.parse_args()

    try:
        items = review_checklist(args.checklist, args.as_of)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))

    flagged = [(task, issues) for task, issues in items if issues]
    print(f"Launch readiness review for {args.as_of}")
    print(f"{len(flagged)} of {len(items)} tasks flagged.")
    for task, issues in flagged:
        print(f"- {task}: {', '.join(issues)}")
    return 1 if flagged else 0


if __name__ == "__main__":
    raise SystemExit(main())
