"""Small SQLite persistence layer for saved stories."""
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "storyspinner.db"


def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    with get_connection() as conn:
        conn.execute("""CREATE TABLE IF NOT EXISTS stories (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            content TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )""")


def save_story(title, genre, content):
    with get_connection() as conn:
        conn.execute(
            "INSERT INTO stories (title, genre, content) VALUES (?, ?, ?)",
            (title.strip() or "Untitled Story", genre, content),
        )


def get_stories():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM stories ORDER BY id DESC").fetchall()


def delete_story(story_id):
    with get_connection() as conn:
        conn.execute("DELETE FROM stories WHERE id = ?", (story_id,))
