
import sqlite3
from contextlib import closing

from flask import Flask, request, jsonify
from lab.database import DB_PATH

app = Flask(__name__)


@app.route("/")
def home():
    return {
        "application": "SQL Injection Testing Lab",
        "status": "running",
        "environment": "local"
    }


@app.route("/products")
def products():
    product_id = request.args.get("id", "1")

    with closing(sqlite3.connect(DB_PATH)) as connection:
        connection.row_factory = sqlite3.Row
        cursor = connection.cursor()

        cursor.execute(
            "SELECT * FROM products WHERE id = ?",
            (product_id,)
        )

        results = cursor.fetchall()

    return jsonify([dict(row) for row in results])


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
