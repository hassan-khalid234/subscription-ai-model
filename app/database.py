import sqlite3

DB_NAME = "subscriptions1.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            cost REAL NOT NULL,
            last_used TEXT NOT NULL,
            frequency TEXT,
            category TEXT
        )
    """)

    conn.commit()
    conn.close()

create_table()
