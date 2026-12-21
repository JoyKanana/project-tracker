
from models.base import Base


class User(Base):
    """Represents a user in the project tracker."""

    def __init__(self, name, email):
        super().__init__(name)
        self.email = email
        self.projects = []

    def add_project(self, project_id):
        if project_id not in self.projects:
            self.projects.append(project_id)

    def __str__(self):
        return f"User {self.id}: {self.name} ({self.email})"
