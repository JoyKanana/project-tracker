
from models.base import Base


class Project(Base):
    """Represents a project."""

    def __init__(self, title, description, due_date, user_id):
        super().__init__(title)
        self.description = description
        self.due_date = due_date
        self.user_id = user_id
        self.tasks = []

    @property
    def title(self):
        return self.name

    @title.setter
    def title(self, value):
        if not value.strip():
            raise ValueError("Project title cannot be empty")
        self.name = value

    def add_task(self, task_id):
        if task_id not in self.tasks:
            self.tasks.append(task_id)

    def __str__(self):
        return f"Project {self.id}: {self.title}"
