
from models.base import Base


class Task(Base):
    """Represents a task within a project."""

    def __init__(self, title, project_id, assigned_to=None):
        super().__init__(title)
        self.project_id = project_id
        self.assigned_to = assigned_to or []
        self.status = "Pending"

    def add_contributor(self, user_id):
        if user_id not in self.assigned_to:
            self.assigned_to.append(user_id)

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        return f"Task {self.id}: {self.name} - {self.status}"
