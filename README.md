# Project Time Tracker

Tracks project tasks and time entries in SQLite and exports a CSV report.

[Run the project](#quick-start) · [Verification](#verification) · [Files](#repository-map)

| | |
| --- | --- |
| Stack | Python · SQLite · CSV |
| Entry point | [`tracker.py`](tracker.py) |
| Focus | python · sqlite · cli · time-tracking |

## How it works

`CLI commands → relational storage → per-task aggregation → CSV`

## Quick start

```sh
python tracker.py project Portfolio
python tracker.py task Portfolio "Write the case study"
python tracker.py log 1 45
python tracker.py done 1
python tracker.py report --project Portfolio
```

Use the task ID printed by the `task` command. Supply `--db path/to/file.db` before the command to use a different database. Start from [ProductManagement.ipynb](ProductManagement.ipynb) to see the earlier interactive prototype and chart ideas.

The command-line tool uses only the Python standard library.

## Verification

A standalone run logged two entries, marked a task complete, and returned a total of 45 minutes in its CSV report.

## Repository map

| Path | Purpose |
| --- | --- |
| [`tracker.py`](tracker.py) | SQLite command-line tool |
| [`ProductManagement.ipynb`](ProductManagement.ipynb) | Prototype |

## Scope

The command-line tool uses a local database file. The notebook records the earlier interactive prototype.
