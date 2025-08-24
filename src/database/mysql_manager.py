import mysql.connector


class MySQLManager:
    """Handles MySQL database operations."""

    def __init__(self, host="localhost", user="root", password="", database="todo_db"):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.conn = self.create_connection()
        self.initialize_db()

    def create_connection(self):
        """Creates a database connection to the MySQL database."""
        return mysql.connector.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            database=self.database,
        )

    def initialize_db(self):
        """Initializes the database and creates the tasks table if it does not exist."""
        query = (
            "CREATE TABLE IF NOT EXISTS tasks ("
            "id INT AUTO_INCREMENT PRIMARY KEY,"
            "title VARCHAR(255) NOT NULL,"
            "description TEXT,"
            "completed BOOLEAN NOT NULL DEFAULT FALSE"
            ")"
        )
        cursor = self.conn.cursor()
        cursor.execute(query)
        self.conn.commit()
        cursor.close()

    def execute_query(self, query: str, params: tuple = ()):
        """Executes a query with optional parameters.

        Args:
            query (str): The SQL query to execute.
            params (tuple, optional): The parameters to include in the query. Defaults to ().
        """
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        self.conn.commit()
        cursor.close()

    def fetch_all(self, query: str, params: tuple = ()) -> list[tuple]:
        """Fetches all rows from a query.

        Args:
            query (str): The SQL query to execute.
            params (tuple, optional): The parameters to include in the query. Defaults to ().

        Returns:
            list[tuple]: A list of rows returned by the query.
        """
        cursor = self.conn.cursor()
        cursor.execute(query, params)
        results = cursor.fetchall()
        cursor.close()
        return results

    def close(self):
        """Closes the database connection."""
        self.conn.close()
