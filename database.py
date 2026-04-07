import sqlite3

DB_NAME = "university.db"

def connect():
    return sqlite3.connect(DB_NAME)

def create_tables():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS employees (
        id INTEGER PRIMARY KEY,
        last_name TEXT,
        first_name TEXT,
        birth_date TEXT,
        salary REAL,
        type TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS professors (
        id INTEGER,
        rank TEXT,
        field TEXT,
        courses TEXT,
        admin_position TEXT,
        FOREIGN KEY(id) REFERENCES employees(id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS administrators (
        id INTEGER,
        job_title TEXT,
        FOREIGN KEY(id) REFERENCES employees(id)
    )
    """)

    conn.commit()
    conn.close()
