import os
import sqlite3
from flask import Flask, request, redirect, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <title>De 04 - User App (DH52300096)</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; }
        table { border-collapse: collapse; width: 420px; margin-top: 15px; }
        th, td { border: 1px solid #333; padding: 8px 12px; text-align: left; }
        th { background: #e9ecef; }
        input, button { padding: 6px 10px; }
    </style>
</head>
<body>
    <h2>Quan ly User - Feature Add Users - Ca 2(PR Merged)</h2>
    <p><b>SV:</b> Vo Thanh Thai Anh | <b>MSSV:</b> DH52300096 | <b>DB:</b> {{ db_type }}</p>
    <form method="POST" action="/add">
        <input type="text" name="name" placeholder="Nhap ten user..." required>
        <button type="submit">Them User</button>
    </form>
    <table>
        <tr><th>ID</th><th>Name</th></tr>
        {% for u in users %}
        <tr><td>{{ u[0] }}</td><td>{{ u[1] }}</td></tr>
        {% endfor %}
    </table>
</body>
</html>
"""

def use_mysql():
    return bool(os.environ.get("DB_HOST"))

def get_conn():
    if use_mysql():
        import mysql.connector
        return mysql.connector.connect(
            host=os.environ.get("DB_HOST"),
            port=int(os.environ.get("DB_PORT", 3306)),
            user=os.environ.get("DB_USERNAME", "root"),
            password=os.environ.get("DB_PASSWORD", "123456"),
            database=os.environ.get("DB_DATABASE", "de03db"),
        )
    conn = sqlite3.connect("users.db")
    conn.execute("CREATE TABLE IF NOT EXISTS user (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL)")
    if conn.execute("SELECT COUNT(*) FROM user").fetchone()[0] == 0:
        conn.executemany("INSERT INTO user (name) VALUES (?)", [("Vo Thanh Thai Anh",), ("Nguyen Van A",)])
        conn.commit()
    return conn

@app.route("/")
def index():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name FROM user")
    users = cur.fetchall()
    cur.close()
    conn.close()
    return render_template_string(HTML, users=users, db_type="MySQL 8.0" if use_mysql() else "SQLite")

@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()
    if name:
        conn = get_conn()
        cur = conn.cursor()
        if use_mysql():
            cur.execute("INSERT INTO user (name) VALUES (%s)", (name,))
        else:
            cur.execute("INSERT INTO user (name) VALUES (?)", (name,))
        conn.commit()
        cur.close()
        conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))