import sqlite3
from sqlite3 import Connection

DB_NAME = "data/todo.db"


class DBManager:
    """Handles SQLite database operations."""

    def __init__(self, db_name: str = DB_NAME):
        self.db_name = db_name
        self.conn = self.create_connection()
        self.initialize_db()

    def create_connection(self) -> Connection:
        """Creates a database connection to the SQLite database.

        Returns:
            Connection: The database connection object.
        """
        return sqlite3.connect(self.db_name)

    def initialize_db(self) -> None:
        """Initializes the database and creates the tasks table if it does not exist."""
        query = (
            "CREATE TABLE IF NOT EXISTS tasks ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT,"
            "title TEXT NOT NULL,"
            "description TEXT,"
            "completed INTEGER NOT NULL DEFAULT 0"
            ")"
        )
        self.conn.execute(query)
        self.conn.commit()

    def execute_query(self, query: str, params: tuple = ()) -> sqlite3.Cursor:
        """Executes a query with optional parameters.

        Args:
            query (str): The SQL query to execute.
            params (tuple, optional): The parameters to include in the query. Defaults to ().

        Returns:
            sqlite3.Cursor: The cursor object after executing the query.
        """
        cur = self.conn.cursor()
        cur.execute(query, params)
        self.conn.commit()
        return cur

    def fetch_all(self, query: str, params: tuple = ()) -> list[tuple]:
        """Fetches all rows from a query.

        Args:
            query (str): The SQL query to execute.
            params (tuple, optional): The parameters to include in the query. Defaults to ().

        Returns:
            list[tuple]: A list of rows returned by the query.
        """
        cur = self.conn.cursor()
        cur.execute(query, params)
        return cur.fetchall()

    def close(self) -> None:
        """Closes the database connection."""
        self.conn.close()
