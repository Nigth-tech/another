from db import get_db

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
        "SELECT password FROM users WHERE username = ?",
        (username,)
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
