# db_failure.py

import sqlite3

def simulate_db_crash():

    conn = sqlite3.connect("sample.db")

    conn.close()

    try:
        conn.execute("SELECT * FROM users")
    except Exception as e:
        print("Database Crash Simulated")
        return str(e)