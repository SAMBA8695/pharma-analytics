# analytics/db.py

import sqlite3

DB_PATH = "analytics.db"

def get_conn():
    return sqlite3.connect(DB_PATH)


def init_db():
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS issues (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        product TEXT,
        issue_type TEXT,
        description TEXT,
        severity TEXT,
        source TEXT,
        batch TEXT,
        region TEXT,
        date TEXT
    )
    """)

    conn.commit()
    conn.close()


def insert_issue(issue: dict):
    conn = get_conn()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO issues (
        product,
        issue_type,
        description,
        severity,
        source,
        batch,
        region,
        date
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        issue.get("product"),
        issue.get("issue_type"),
        issue.get("description"),
        issue.get("severity"),
        issue.get("source"),
        issue.get("batch"),
        issue.get("region"),
        issue.get("date")
    ))

    conn.commit()
    conn.close()
