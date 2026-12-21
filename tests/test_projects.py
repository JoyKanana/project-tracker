
from models.project import Project
from services.tracker import Tracker


def test_create_project():
    project = Project(
        "Website",
        "Company website",
        "2027-03-10",
        1
    )

    assert project.title == "Website"
    assert project.description == "Company website"
    assert project.user_id == 1


def test_add_project(tmp_path):
    tracker = Tracker()
    tracker.users = []
    tracker.projects = []
    tracker.tasks = []

    tracker.user_file = str(tmp_path / "users.json")
    tracker.project_file = str(tmp_path / "projects.json")
    tracker.task_file = str(tmp_path / "tasks.json")

    user = tracker.add_user("Mary", "mary@gmail.com")
    project = tracker.add_project(
        "Website", "Company website", "2027-03-10", user.id
    )

    assert project.title == "Website"
    assert project.id in user.projects


def test_project_requires_valid_user():
    tracker = Tracker()

    try:
        tracker.add_project("Website", "Test", "2027-03-10", 99999)
        assert False
    except ValueError:
        assert True
