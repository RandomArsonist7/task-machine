
import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
DATABASE_PATH = DATA_DIR / "task_machine.db"


def get_connection():
    DATA_DIR.mkdir(exist_ok=True)

    connection = sqlite3.connect(DATABASE_PATH)
    connection.row_factory = sqlite3.Row

    return connection


def initialize_database():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                category TEXT NOT NULL DEFAULT 'General',
                priority TEXT NOT NULL DEFAULT 'Normal',
                deadline TEXT,
                is_completed INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()


def add_task(title, category="General", priority="Normal", deadline=None):
    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tasks (title, category, priority, deadline)
            VALUES (?, ?, ?, ?)
            """,
            (title, category, priority, deadline)
        )

        return cursor.lastrowid


def get_tasks(include_completed=False):
    with get_connection() as connection:
        if include_completed:
            rows = connection.execute(
                "SELECT * FROM tasks ORDER BY created_at DESC"
            ).fetchall()
        else:
            rows = connection.execute(
                """
                SELECT * FROM tasks
                WHERE is_completed = 0
                ORDER BY created_at DESC
                """
            ).fetchall()

        return [dict(row) for row in rows]


def complete_task(task_id):
    with get_connection() as connection:
        connection.execute(
            "UPDATE tasks SET is_completed = 1 WHERE id = ?",
            (task_id,)
        )


def delete_task(task_id):
    with get_connection() as connection:
        connection.execute(
            "DELETE FROM tasks WHERE id = ?",
            (task_id,)
        )


def update_task(task_id, title, category, priority, deadline=None):
    with get_connection() as connection:
        connection.execute(
            """
            UPDATE tasks
            SET title = ?, category = ?, priority = ?, deadline = ?
            WHERE id = ?
            """,
            (title, category, priority, deadline, task_id)
        )
