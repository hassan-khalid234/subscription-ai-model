import sqlite3

DB_NAME = "subscriptions.db"

def get_connection():
    return sqlite3.connect(DB_NAME, check_same_thread=False)

def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            cost REAL,
            last_used TEXT,
            frequency TEXT,
            category TEXT
        )
    """)
    conn.commit()
    conn.close()

# Create table on import
create_table()