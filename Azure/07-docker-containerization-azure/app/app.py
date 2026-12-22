import os
import pymysql
from flask import Flask

app = Flask(__name__)

def db():
    return pymysql.connect(
        host=os.environ.get("DB_HOST", "db"),
        user=os.environ.get("DB_USER", "app"),
        password=os.environ.get("DB_PASSWORD", ""),
        database=os.environ.get("DB_NAME", "appdb"),
        autocommit=True,
        connect_timeout=3,
    )

@app.get("/health")
def health():
    return "OK\n"

@app.get("/")
def home():
    try:
        with db() as conn, conn.cursor() as cur:
            cur.execute("CREATE TABLE IF NOT EXISTS visits (id INT AUTO_INCREMENT PRIMARY KEY)")
            cur.execute("INSERT INTO visits VALUES ()")
            cur.execute("SELECT COUNT(*) FROM visits")
            count = cur.fetchone()[0]
        return f"<h1>CIE Project 07</h1><p>Visits saved in MySQL: {count}</p>"
    except Exception:
        return "<h1>CIE Project 07</h1><p>Database not connected</p>", 503
