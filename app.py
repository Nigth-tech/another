import jwt
import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify,session
from models import create_users_table, insert_user, get_user_by_username ,get_notes_by_user ,get_note_by_id, create_note ,create_note_table , update_note,delete_note,require_login, get_user_by_id
from utils import hash_password, verify_password
from functools import wraps

# load variables from .env file
load_dotenv()

app = Flask(__name__)

SECRET_KEY = "super-secret-key"  # env var later

# REQUIRED for sessions
# secret key signs the session so it cannot be modified
# read secret key safely
app.secret_key = os.getenv("SECRET_KEY")

# create table when app starts
create_users_table()

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    # basic validation
    if not data or "username" not in data or "password" not in data:
        return jsonify({"error": "Missing data"}), 400

    username = data["username"]
    password = hash_password(data["password"])  # hash before saving

    try:
        insert_user(username, password)
    except Exception:
        return jsonify({"error": "Username already exists"}), 400

    return jsonify({"message": "User created"}), 201




@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Missing data"}), 400

    user = get_user_by_username(data["username"])

    if not user:
        return jsonify({"error": "User not found"}), 404

    # user["password"] comes from database
    if not verify_password(user[2], data["password"]):
        return jsonify({"error": "Wrong password"}), 401
    

    token= jwt.encode(
        {"user_id":user[0]},
        SECRET_KEY,
        algorithm="HS256"
    )
   
    # old sessions
    # store user id in session (NOT password)
    #session["user_id"] = user["id"]


    return jsonify({"token": token,
                   "message":"logged in succesfully"}), 200


#@app.route("/profile")
#@require_jwt
#def profile():
    # check if user is logged in
 #   if "user_id" not in session:
  #      return jsonify({"error": "Unauthorized"}), 401

   # return jsonify({"message": "Welcome to your profile"})



def require_jwt(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
       # first thing we do is to know is this person allowed to do this action
        #check if user is logged in
    
       
     auth_header = request.headers.get("Authorization")

     if not auth_header:
            return jsonify({"error": "Missing token"}), 401

     try:
            token = auth_header.split(" ")[1]  # Bearer TOKEN
            payload = jwt.decode(
                token,
                SECRET_KEY,
                algorithms=["HS256"]
            )
     except:
            return jsonify({"error": "Invalid token"}), 401

     request.user_id = payload["user_id"]
     return f(*args, **kwargs)

    return wrapper 

@app.route("/profile")
@require_jwt
def profile():
    user_id = request.user_id
    user = get_user_by_id(user_id)

    return jsonify({
        "id": user[0],
        "username": user[1]
    })



@app.route("/logout")
def logout():
    # remove user from session
    session.pop("user_id", None)

    return jsonify({"message": "Logged out"})


#----------------------------------------------------------------------------------------------------------------
#----------------------------------------------------------------------------------------------------------------

create_note_table()

@app.route("/notes",methods=["POST"])
def add_note ():
  
    if not require_login():
        return jsonify({"error": "Unauthorized"}), 401
   
    data=request.get_json()
    title= data.get("title")
    content= data.get("content")
   
    if not content or not title:
        return jsonify({"error": "Missing data"}), 400
    
    # user_id comes from session, NOT request
    user_id = session["user_id"]

    create_note(title, content, user_id)
    return jsonify({"message":"note created"})

@app.route("/notes",methods=["GET"])
def get_my_note():
    if not require_login():
        return jsonify({"error": "Unauthorized"}), 401
    
    user_id = session["user_id"]

    note= get_notes_by_user(user_id)

    return jsonify(note), 200

@app.route("/notes/<int:note_id>", methods=["PUT"])
def edit_note(note_id):
    if not require_login():
        return jsonify({"error": "Unauthorized"}), 401

    data = request.get_json()
    title = data.get("title")
    content = data.get("content")

    # fetch note from DB
    note = get_note_by_id(note_id)

    if not note:
        return jsonify({"error": "Note not found"}), 404

    # AUTHORIZATION CHECK
    if note["user_id"] != session["user_id"]:
        return jsonify({"error": "Forbidden"}), 403

    update_note(note_id, title, content)

    return jsonify({"message": "Note updated"}), 200

@app.route("/notes/<int:note_id>", methods=["DELETE"])
def remove_note(note_id):
    if not require_login():
        return jsonify({"error": "Unauthorized"}), 401

    note = get_note_by_id(note_id)

    if  note is None:
        return jsonify({"error": "Note not found"}), 404

    # only owner can delete
    if note["user_id"] != session["user_id"]:
        return jsonify({"error": "Forbidden"}), 403

    delete_note(note_id)

    return jsonify({"message": "Note deleted"}), 200


if __name__ == "__main__":
    app.run(debug=True)
