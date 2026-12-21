
import json

from models.user import User
from models.project import Project
from models.task import Task


class Tracker:
    """Manages users, projects, tasks and JSON storage."""

    def __init__(self):
        self.users = []
        self.projects = []
        self.tasks = []

        self.user_file = "storage/users.json"
        self.project_file = "storage/projects.json"
        self.task_file = "storage/tasks.json"

        self.load_data()

    def save_data(self):
        """Save all tracker data to JSON files."""
        data_sets = [
            (self.user_file, [
                {"id": u.id, "name": u.name, "email": u.email,
                 "projects": u.projects} for u in self.users
            ]),
            (self.project_file, [
                {"id": p.id, "title": p.title,
                 "description": p.description, "due_date": p.due_date,
                 "user_id": p.user_id, "tasks": p.tasks}
                for p in self.projects
            ]),
            (self.task_file, [
                {"id": t.id, "title": t.name,
                 "project_id": t.project_id,
                 "assigned_to": t.assigned_to, "status": t.status}
                for t in self.tasks
            ])
        ]

        for filename, data in data_sets:
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

    def load_data(self):
        """Load saved data from JSON files."""
        try:
            with open(self.user_file, encoding="utf-8") as file:
                users = json.load(file)

            with open(self.project_file, encoding="utf-8") as file:
                projects = json.load(file)

            with open(self.task_file, encoding="utf-8") as file:
                tasks = json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            users, projects, tasks = [], [], []

        self.users = []
        self.projects = []
        self.tasks = []

        for item in users:
            user = User(item["name"], item["email"])
            user.id = item["id"]
            user.projects = item["projects"]
            self.users.append(user)

        for item in projects:
            project = Project(
                item["title"], item["description"],
                item["due_date"], item["user_id"]
            )
            project.id = item["id"]
            project.tasks = item["tasks"]
            self.projects.append(project)

        for item in tasks:
            task = Task(
                item["title"], item["project_id"], item["assigned_to"]
            )
            task.id = item["id"]
            task.status = item["status"]
            self.tasks.append(task)

        from models.base import Base
        all_ids = [obj.id for obj in self.users + self.projects + self.tasks]
        Base._next_id = max(all_ids, default=0) + 1

    def add_user(self, name, email):
        """Register a new user."""
        user = User(name, email)
        self.users.append(user)
        self.save_data()
        return user

    def add_project(self, title, description, due_date, user_id):
        """Create a project for an existing user."""
        user = next((u for u in self.users if u.id == user_id), None)
        if user is None:
            raise ValueError("User not found")

        project = Project(title, description, due_date, user_id)
        self.projects.append(project)
        user.add_project(project.id)
        self.save_data()
        return project

    def add_task(self, title, project_id, assigned_to=None):
        """Add a task to an existing project."""
        project = next(
            (p for p in self.projects if p.id == project_id), None
        )
        if project is None:
            raise ValueError("Project not found")

        task = Task(title, project_id, assigned_to)
        self.tasks.append(task)
        project.add_task(task.id)
        self.save_data()
        return task

    def edit_project(self, project_id, title=None, description=None,
                     due_date=None):
        """Update an existing project."""
        project = next(
            (p for p in self.projects if p.id == project_id), None
        )
        if project is None:
            raise ValueError("Project not found")

        if title is not None:
            if not title.strip():
                raise ValueError("Project title cannot be empty")
            project.title = title

        if description is not None:
            project.description = description

        if due_date is not None:
            project.due_date = due_date

        self.save_data()
        return project

    def edit_task(self, task_id, title=None, assigned_to=None):
        """Update an existing task."""
        task = next(
            (t for t in self.tasks if t.id == task_id), None
        )
        if task is None:
            raise ValueError("Task not found")

        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            task.name = title

        if assigned_to is not None:
            task.assigned_to = assigned_to

        self.save_data()
        return task

    def complete_task(self, task_id):
        """Mark a task as completed."""
        task = next((t for t in self.tasks if t.id == task_id), None)
        if task is None:
            raise ValueError("Task not found")

        task.complete()
        self.save_data()
        return task
