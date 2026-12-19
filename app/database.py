from pathlib import Path
import sqlite3

DB_PATH = Path(__file__).resolve().parent.parent / "leadflow.db"

def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS conversations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                customer_name TEXT NOT NULL,
                customer_email TEXT NOT NULL DEFAULT '',
                message TEXT NOT NULL,
                response TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'bot_replied',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

def save_conversation(customer_name, customer_email, message, response, status):
    with get_connection() as conn:
        cursor = conn.execute(
            """INSERT INTO conversations
               (customer_name, customer_email, message, response, status)
               VALUES (?, ?, ?, ?, ?)""",
            (customer_name, customer_email, message, response, status),
        )
        conn.commit()
        return cursor.lastrowid

def list_conversations():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM conversations ORDER BY id DESC LIMIT 100"
        ).fetchall()
        return [dict(row) for row in rows]
