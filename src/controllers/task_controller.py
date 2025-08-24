"""
controllers/task_controller.py

Handles business logic for tasks in the To-Do List app.

Classes:
    - TaskController: Provides methods to add, update, delete, and retrieve tasks.
"""

from src.database.db_manager import DBManager
from src.models.task import Task


class TaskController:
    """Handles CRUD operations for tasks."""

    def __init__(self):
        self.db = DBManager()

    def add_task(self, title: str, description: str = "") -> int:
        query = "INSERT INTO tasks (title, description) VALUES (?, ?)"
        cur = self.db.execute_query(query, (title, description))
        return cur.lastrowid

    def get_tasks(self) -> list:
        query = "SELECT id, title, description, completed FROM tasks"
        rows = self.db.fetch_all(query)
        return [Task(id_, title, desc, bool(comp)) for id_, title, desc, comp in rows]

    def update_task(self, id_: int, title: str, description: str, completed: bool):
        query = (
            "UPDATE tasks SET title = ?, description = ?, completed = ? WHERE id = ?"
        )
        self.db.execute_query(query, (title, description, int(completed), id_))

    def delete_task(self, id_: int):
        query = "DELETE FROM tasks WHERE id = ?"
        self.db.execute_query(query, (id_,))

    def close(self):
        self.db.close()
