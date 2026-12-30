
import sqlite3
import pytest

from contextlib import closing
from lab import database


@pytest.fixture
def temporary_database(tmp_path, monkeypatch):
    db_path = tmp_path / "test_lab.db"

    monkeypatch.setattr(database, "DB_PATH", db_path)

    return db_path


def test_database_creation(temporary_database):
    assert not temporary_database.exists()

    database.initialize_database()

    assert temporary_database.exists()


def test_products_table_schema(temporary_database):
    database.initialize_database()

    with closing(sqlite3.connect(temporary_database)) as connection:
        columns = connection.execute(
            "PRAGMA table_info(products)"
        ).fetchall()

    assert [column[1] for column in columns] == [
        "id", "name", "price"
    ]

    assert [column[2] for column in columns] == [
        "INTEGER", "TEXT", "REAL"
    ]

    assert columns[0][5] == 1
    assert columns[1][3] == 1
    assert columns[2][3] == 1


def test_initial_product_records(temporary_database):
    database.initialize_database()

    with closing(sqlite3.connect(temporary_database)) as connection:
        records = connection.execute(
            "SELECT * FROM products ORDER BY id"
        ).fetchall()

    assert records == [
        (1, "Laptop", 899.99),
        (2, "Keyboard", 49.99),
        (3, "Mouse", 29.99),
        (4, "Monitor", 249.99)
    ]


def test_repeated_initialization(temporary_database):
    database.initialize_database()
    database.initialize_database()

    with closing(sqlite3.connect(temporary_database)) as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM products"
        ).fetchone()[0]

    assert count == 4
