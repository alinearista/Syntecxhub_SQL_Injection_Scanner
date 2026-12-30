from contextlib import closing
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "lab.db"


def initialize_database():
    with closing(sqlite3.connect(DB_PATH)) as connection, connection:
        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY,
                name TEXT NOT NULL,
                price REAL NOT NULL
            )
        """)

        cursor.executemany("""
            INSERT OR IGNORE INTO products (id, name, price)
            VALUES (?, ?, ?)
        """, [
            (1, "Laptop", 899.99),
            (2, "Keyboard", 49.99),
            (3, "Mouse", 29.99),
            (4, "Monitor", 249.99)
        ])

        connection.commit()

    print("Database initialized successfully.")


if __name__ == "__main__":
    initialize_database()