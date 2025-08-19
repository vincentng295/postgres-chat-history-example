from flask import Flask, request, jsonify
import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

def get_connection():
    return psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        host=DB_HOST,
        port=DB_PORT
    )

@app.route("/")
def home():
    return {"message": "Flask API is running 🚀"}

@app.route("/messages", methods=["GET"])
def get_messages():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, session_id, message FROM chat_history;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([{"id": r[0], "session_id": r[1], "message": r[2]} for r in rows])

@app.route("/messages", methods=["POST"])
def add_message():
    data = request.json
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO chat_history (session_id, message) VALUES (%s, %s) RETURNING id;",
        (data["session_id"], data["message"])
    )
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close()
    conn.close()
    return {"id": new_id, "session_id": data["session_id"], "message": data["message"]}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
