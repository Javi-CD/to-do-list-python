"""
models/task.py

Defines the Task model for the To-Do List app.

Classes:
    - Task: Represents a to-do task with id, title, description, and completed status.
"""


class Task:
    """Represents a to-do task."""

    def __init__(
        self, id_: int, title: str, description: str = "", completed: bool = False
    ):
        self.id = id_
        self.title = title
        self.description = description
        self.completed = completed

    def __repr__(self):
        """Represents the Task object as a string.

        Returns:
            str: A string representation of the Task object.
        """
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
