# Project and Task Time Tracker

A local Python command-line tool for tracking project tasks and time. SQLite stores projects, task status, and individual time entries across sessions. The report command emits a CSV that can be opened in a spreadsheet or loaded into a dashboard.

```sh
python tracker.py project Portfolio
python tracker.py task Portfolio "Write the case study"
python tracker.py log 1 45
python tracker.py done 1
python tracker.py report --project Portfolio
```

Use the task ID printed by the `task` command. Supply `--db path/to/file.db` before the command to use a different database. Start from [ProductManagement.ipynb](ProductManagement.ipynb) to see the earlier interactive prototype and chart ideas.

The command-line tool uses only the Python standard library.
