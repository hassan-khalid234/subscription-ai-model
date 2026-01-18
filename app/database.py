import sqlite3

def create_connection():
    conn = sqlite3.connect("subscriptions.db", check_same_thread=False)
    return conn

def create_table():
    conn = create_connection()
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

create_table()