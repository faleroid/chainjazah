
import sqlite3

from flask import current_app


def get_db():
    connection = sqlite3.connect(
        current_app.config["DATABASE_PATH"]
    )

    connection.row_factory = sqlite3.Row

    return connection


def init_db():
    db = get_db()

    db.executescript("""
        CREATE TABLE IF NOT EXISTS admins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS activity_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            admin_id INTEGER,
            action TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY(admin_id) REFERENCES admins(id)
        );
    """)

    db.commit()
    db.close()


def log_activity(admin_id, action, description):
    db = get_db()

    db.execute(
        """
        INSERT INTO activity_logs
        (admin_id, action, description)
        VALUES (?, ?, ?)
        """,
        (admin_id, action, description)
    )

    db.commit()
    db.close()
