import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()

def get_db():
    # connect to the database file
    db_name = os.getenv("DATABASE_NAME")  # read from env   
    conn = sqlite3.connect(db_name) 
    conn.row_factory = sqlite3.Row
#DB name is hidden
#Can change DB without touching code
    # allow rows to behave like dictionaries
    # example: row["username"] instead of row[1]
    

    return conn

