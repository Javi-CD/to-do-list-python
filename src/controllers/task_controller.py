from ..database.db_manager import DBManager
from ..models.task import Task


class TaskController:
    """Handles CRUD operations for tasks."""

    def __init__(self, use_mysql=False):
        if use_mysql:
            from ..database.mysql_manager import MySQLManager

            self.db = MySQLManager()
        else:
            self.db = DBManager()

    def add_task(self, title: str, description: str = "") -> int | None:
        """Adds a new task to the database.

        Args:
            title (str): The title of the task.
            description (str, optional): The description of the task. Defaults to "".

        Returns:
            int: The ID of the newly created task.
        """
        if (
            hasattr(self.db, "__class__")
            and self.db.__class__.__name__ == "MySQLManager"
        ):
            query = "INSERT INTO tasks (title, description) VALUES (%s, %s)"
            cursor = self.db.conn.cursor()
            cursor.execute(query, (title, description))
            self.db.conn.commit()
            last_id = cursor.lastrowid
            cursor.close()
            return last_id
        else:
            query = "INSERT INTO tasks (title, description) VALUES (?, ?)"
            cur = self.db.execute_query(query, (title, description))
            return cur.lastrowid

    def get_tasks(self) -> list[Task]:
        """Fetches all tasks from the database.

        Returns:
            list[Task]: A list of Task objects.
        """
        if (
            hasattr(self.db, "__class__")
            and self.db.__class__.__name__ == "MySQLManager"
        ):
            query = "SELECT id, title, description, completed FROM tasks"
            cursor = self.db.conn.cursor()
            cursor.execute(query)
            rows = cursor.fetchall()
            cursor.close()
            return [
                Task(id_, title, desc, bool(comp)) for id_, title, desc, comp in rows
            ]
        else:
            query = "SELECT id, title, description, completed FROM tasks"
            rows = self.db.fetch_all(query)
            return [
                Task(id_, title, desc, bool(comp)) for id_, title, desc, comp in rows
            ]

    def update_task(self, id_: int, title: str, description: str, completed: bool):
        """Updates an existing task in the database.

        Args:
            id_ (int): The ID of the task to update.
            title (str): The new title of the task.
            description (str): The new description of the task.
            completed (bool): The new completion status of the task.
        """
        if (
            hasattr(self.db, "__class__")
            and self.db.__class__.__name__ == "MySQLManager"
        ):
            query = "UPDATE tasks SET title = %s, description = %s, completed = %s WHERE id = %s"
            cursor = self.db.conn.cursor()
            cursor.execute(query, (title, description, int(completed), id_))
            self.db.conn.commit()
            cursor.close()
        else:
            query = "UPDATE tasks SET title = ?, description = ?, completed = ? WHERE id = ?"
            self.db.execute_query(query, (title, description, int(completed), id_))

    def delete_task(self, id_: int):
        """Deletes a task from the database.

        Args:
            id_ (int): The ID of the task to delete.
        """
        if (
            hasattr(self.db, "__class__")
            and self.db.__class__.__name__ == "MySQLManager"
        ):
            query = "DELETE FROM tasks WHERE id = %s"
            cursor = self.db.conn.cursor()
            cursor.execute(query, (id_,))
            self.db.conn.commit()
            cursor.close()
        else:
            query = "DELETE FROM tasks WHERE id = ?"
            self.db.execute_query(query, (id_,))

    def close(self) -> None:
        """Closes the database connection."""
        self.db.close()
