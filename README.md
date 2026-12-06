# Product Launch Readiness

A Python tool that reviews a product launch checklist and flags blockers, overdue tasks, and missing owners before go-live.

Use it before a go/no-go meeting to see which tasks need follow-up and why. The sample checklist is fictional.

## Run the example

From the repository directory, run this command with Python 3.10 or later. The tool uses only the Python standard library.

```sh
python3 check_readiness.py sample_checklist.csv --as-of 2026-12-06
```

```text
Launch readiness review for 2026-12-06
3 of 5 tasks flagged.
- Complete checkout regression testing: BLOCKED, OVERDUE (due 2026-12-04)
- Confirm support escalation path: OVERDUE (due 2026-12-05)
- Approve customer announcement: MISSING OWNER
```

## Review your own checklist

Use the same CSV headers as the sample.

| Column | What to enter |
| --- | --- |
| `task` | A short, specific task name |
| `owner` | The person or team accountable for the task |
| `due_date` | A date in `YYYY-MM-DD` format |
| `status` | `not started`, `in progress`, `blocked`, or `done` |

Run `python3 check_readiness.py your_checklist.csv` to review against today's date. An open task becomes overdue the day after its due date. A task can have multiple flags. The script exits with code `0` for a clean checklist, `1` when it finds flags, and `2` when it cannot review the input.
