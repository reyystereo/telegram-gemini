from src.database.connection import DatabaseConnection


def test_database_connection():

    connection = DatabaseConnection().connect()

    assert connection is not None

    connection.close()
