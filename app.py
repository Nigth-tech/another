import os
from dotenv import load_dotenv
from flask import Flask, request, jsonify
from models import create_users_table, insert_user, get_user_by_username
from utils import hash_password, verify_password

# load variables from .env file
load_dotenv()

app = Flask(__name__)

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
    if not verify_password(user["password"], data["password"]):
        return jsonify({"error": "Wrong password"}), 401

    return jsonify({"message": "Login successful"}), 200

if __name__ == "__main__":
    app.run(debug=True)
