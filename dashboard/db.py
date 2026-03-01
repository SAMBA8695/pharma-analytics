import sqlite3
import pandas as pd

DB = "analytics.db"


def load_table(name):
    conn = sqlite3.connect(DB)
    df = pd.read_sql(f"SELECT * FROM {name}", conn)
    conn.close()
    return df
