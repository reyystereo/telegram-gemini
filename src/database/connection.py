from pathlib import Path
import sqlite3


DEFAULT_DATABASE = Path("data/memory.db")


class DatabaseConnection:
    """
    Mengelola koneksi SQLite.
    """

    def __init__(
        self,
        database: Path = DEFAULT_DATABASE,
    ):

        self.database = database

        self.database.parent.mkdir(
            parents=True,
            exist_ok=True,
        )

    def connect(self) -> sqlite3.Connection:

        return sqlite3.connect(self.database)
