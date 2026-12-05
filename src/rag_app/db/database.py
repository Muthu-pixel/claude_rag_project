import sqlite3
from pathlib import Path

from rag_app.core.config import settings

SCHEMA = Path(__file__).with_name("schema.sql")


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(settings.db_path)
    connection.row_factory = sqlite3.Row  # access columns by name
    return connection


def init_db() -> None:
    connection = get_connection()
    connection.executescript(SCHEMA.read_text(encoding="utf-8"))
    connection.close()


if __name__ == "__main__":
    init_db()
    connection = get_connection()
    for table in ["customers", "products", "orders", "returns"]:
        count = connection.execute(f"SELECT COUNT(*) FROM {table}").fetchone()[0]
        print(table, count)
    connection.close()