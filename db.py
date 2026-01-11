import sqlite3

def get_db():
    # connect to the database file
    conn = sqlite3.connect("database.db")

    # allow rows to behave like dictionaries
    # example: row["username"] instead of row[1]
    conn.row_factory = sqlite3.Row

    return conn

