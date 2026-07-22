import sqlite3

from src.database.schema import DatabaseSchema


def test_database_schema_creates_required_tables():

    connection = sqlite3.connect(":memory:")

    DatabaseSchema().create(connection)

    cursor = connection.cursor()

    cursor.execute(
        """
        SELECT name
        FROM sqlite_master
        WHERE type='table'
        """
    )

    tables = {
        row[0]
        for row in cursor.fetchall()
    }

    assert "conversations" in tables
    assert "messages" in tables

    connection.close()
