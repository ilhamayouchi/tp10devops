import os
from contextlib import closing

import psycopg2
from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def index():
    return jsonify(message="Hello from the API container!")


@app.get("/hello")
def hello():
    return jsonify(message="Hello from updated API!")


@app.get("/data")
def data():
    with closing(psycopg2.connect(
        host=os.getenv("DB_HOST", "db"),
        database=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
        connect_timeout=3,
    )) as conn, conn.cursor() as cur:
        cur.execute("SELECT version()")
        return jsonify(postgres_version=cur.fetchone()[0])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
