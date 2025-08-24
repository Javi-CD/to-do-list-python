"""
database/db_manager.py

Manages SQLite database connections and operations for the To-Do List app.

Functions:
    - create_connection: Establishes a connection to the SQLite database.
    - initialize_db: Creates the tasks table if it does not exist.
    - execute_query: Executes a query with optional parameters.
    - fetch_all: Fetches all rows from a query.
"""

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
        """Creates a database connection to the SQLite database."""
        return sqlite3.connect(self.db_name)

    def initialize_db(self):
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

    def execute_query(self, query: str, params: tuple = ()):
        """Executes a query with optional parameters."""
        cur = self.conn.cursor()
        cur.execute(query, params)
        self.conn.commit()
        return cur

    def fetch_all(self, query: str, params: tuple = ()):
        """Fetches all rows from a query."""
        cur = self.conn.cursor()
        cur.execute(query, params)
        return cur.fetchall()

    def close(self):
        """Closes the database connection."""
        self.conn.close()
