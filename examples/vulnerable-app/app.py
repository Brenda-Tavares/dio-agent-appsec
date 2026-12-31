"""
VULNERABLE lab example: login with SQL Injection.
Do not use this pattern in production. It exists only for defensive analysis.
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

    # VULNERABLE: direct concatenation of untrusted user input into the SQL query
    query = (
        "SELECT id, username FROM users "
        "WHERE username = '" + username + "' AND password = '" + password + "'"
    )

    conn = get_db()
    cur = conn.cursor()
    cur.execute(query)  # the query was already built from untrusted data
    user = cur.fetchone()
    conn.close()

    if user:
        return f"Welcome, {user[1]}!"
    return "Invalid credentials", 401


if __name__ == "__main__":
    # Local lab only
    app.run(host="127.0.0.1", port=5000, debug=False)
