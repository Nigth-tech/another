from db import get_db
from flask import session   
from functools import wraps


# create users table (runs once)
def create_users_table():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
             username TEXT UNIQUE NOT NULL,  
             password TEXT NOT NULL  
        )
    """)
   

    conn.commit()   # save changes
    conn.close()    # close connection

def insert_user(username, password):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO users (username,password) VALUES (?,?)",  
        (username, password)   # placeholders prevent SQL injection
    )

    conn.commit()
    conn.close()

def get_user_by_username(username):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE username = ?",
        (username,)
    )

    user = cursor.fetchone()  # returns ONE row or None
    conn.close()

    return user
def get_user_by_id(user_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE user_id = ?",
        (user_id,)
    )

    user = cursor.fetchone()  # returns ONE row or None
    conn.close()

    return user


def get_all_users():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT id, username FROM users")
    users = cursor.fetchall()   # list of rows

    conn.close()
    return users
#----------------------------------------------------------------------------------------

def create_note_table():
    conn=get_db()
    cursor=conn.cursor()
   
    cursor.execute("""
             CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    content TEXT NOT NULL,
                    user_id INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

   
def create_note(title, content, user_id):
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "INSERT INTO notes (title, content, user_id) VALUES (?, ?, ?)",
        (title, content, user_id)
    )
    conn.commit()
    conn.close()

   
def get_notes_by_user(user_id):
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute(
        "SELECT id, title, content FROM notes WHERE user_id = ?",
        (user_id,)
    )

    rows = cursor.fetchall()
    conn.close()
    notes = []
    for row in rows:
        notes.append({
            "id": row[0],
            "title": row[1],
            "content": row[2]
        })

    return notes

def get_note_by_id(note_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM notes WHERE id = ?",
        (note_id,)
    )

    note = cursor.fetchone()
    conn.close()

    return note

def update_note(note_id, title, content):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "UPDATE notes SET title = ?, content = ? WHERE id = ?",
        (title, content, note_id)
    )

    conn.commit()
    conn.close()

def delete_note(note_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notes WHERE id = ?",
        (note_id,)
    )

    conn.commit()
    conn.close()

def require_login():
    # user must be logged in
    if "user_id" not in session:
        return False
    return True
   

         