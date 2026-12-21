
from models.user import User
from services.tracker import Tracker


def test_create_user():
    user = User("Grace", "grace@gmail.com")

    assert user.name == "Grace"
    assert user.email == "grace@gmail.com"
    assert user.projects == []


def test_add_user(tmp_path):
    tracker = Tracker()
    tracker.users = []
    tracker.projects = []
    tracker.tasks = []

    tracker.user_file = str(tmp_path / "users.json")
    tracker.project_file = str(tmp_path / "projects.json")
    tracker.task_file = str(tmp_path / "tasks.json")

    user = tracker.add_user("Mary", "mary@gmail.com")

    assert user.name == "Mary"
    assert len(tracker.users) == 1
