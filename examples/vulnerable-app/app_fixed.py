"""
FIXED lab example: login with a parameterized query.
Demonstrates SQL Injection mitigation.
"""

import sqlite3
from flask import Flask, request

app = Flask(__name__)


def get_db():
    conn = sqlite3.connect("users.db")
    conn.execute(
        "CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    return conn


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "")
    password = request.form.get("password", "")

    # SAFE: parameterized query (placeholders) separates SQL code from data
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"

    conn = get_db()
    cur = conn.cursor()
    cur.execute(query, (username, password))  # data passed as bound parameters
    user = cur.fetchone()
    conn.close()

    if user:
        return f"Welcome, {user[1]}!"
    return "Invalid credentials", 401


if __name__ == "__main__":
    # Local lab only
    app.run(host="127.0.0.1", port=5000, debug=False)
