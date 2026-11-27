import argparse
from contextlib import closing
import csv
from pathlib import Path
import sqlite3
import sys


def database(path):
    db = sqlite3.connect(path)
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS projects (name TEXT PRIMARY KEY);
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY,
            project TEXT NOT NULL REFERENCES projects(name),
            title TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'open'
        );
        CREATE TABLE IF NOT EXISTS entries (
            id INTEGER PRIMARY KEY,
            task_id INTEGER NOT NULL REFERENCES tasks(id),
            minutes INTEGER NOT NULL CHECK (minutes > 0),
            logged_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
    """)
    return db


def main():
    parser = argparse.ArgumentParser(description='Track time by project and task in a local SQLite file.')
    parser.add_argument('--db', type=Path, default=Path('tracker.db'))
    commands = parser.add_subparsers(dest='action', required=True)
    commands.add_parser('project', help='Create a project.').add_argument('name')
    task = commands.add_parser('task', help='Create a task in a project.')
    task.add_argument('project')
    task.add_argument('title')
    log = commands.add_parser('log', help='Log time against a task.')
    log.add_argument('task_id', type=int)
    log.add_argument('minutes', type=int)
    commands.add_parser('done', help='Mark a task complete.').add_argument('task_id', type=int)
    report = commands.add_parser('report', help='Export a CSV report.')
    report.add_argument('--project')
    args = parser.parse_args()

    try:
        with closing(database(args.db)) as db, db:
            if args.action == 'project':
                db.execute('INSERT INTO projects VALUES (?)', (args.name,))
            elif args.action == 'task':
                result = db.execute('INSERT INTO tasks (project, title) VALUES (?, ?)', (args.project, args.title))
                print(f'Task ID {result.lastrowid}')
            elif args.action == 'log':
                db.execute('INSERT INTO entries (task_id, minutes) VALUES (?, ?)', (args.task_id, args.minutes))
            elif args.action == 'done':
                if db.execute("UPDATE tasks SET status = 'done' WHERE id = ?", (args.task_id,)).rowcount == 0:
                    parser.error('Unknown task ID.')
            else:
                rows = db.execute("""
                    SELECT tasks.project, tasks.id, tasks.title, tasks.status, COALESCE(SUM(entries.minutes), 0)
                    FROM tasks LEFT JOIN entries ON entries.task_id = tasks.id
                    WHERE ? IS NULL OR tasks.project = ?
                    GROUP BY tasks.id
                    ORDER BY tasks.project, tasks.id
                """, (args.project, args.project))
                writer = csv.writer(sys.stdout, lineterminator='\n')
                writer.writerow(['project', 'task_id', 'title', 'status', 'minutes'])
                writer.writerows(rows)
    except sqlite3.Error as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
