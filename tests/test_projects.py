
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

def test_edit_project_and_persist(tmp_path):
    tracker = Tracker()
    tracker.users = []
    tracker.projects = []
    tracker.tasks = []

    tracker.user_file = str(tmp_path / "users.json")
    tracker.project_file = str(tmp_path / "projects.json")
    tracker.task_file = str(tmp_path / "tasks.json")

    user = tracker.add_user("Mary", "mary@gmail.com")
    project = tracker.add_project(
        "Website", "Old description", "2027-03-10", user.id
    )

    tracker.edit_project(
        project.id,
        title="New Website",
        description="Updated description",
        due_date="2027-04-10"
    )

    new_tracker = Tracker()
    new_tracker.user_file = tracker.user_file
    new_tracker.project_file = tracker.project_file
    new_tracker.task_file = tracker.task_file
    new_tracker.load_data()

    saved_project = new_tracker.projects[0]

    assert saved_project.title == "New Website"
    assert saved_project.description == "Updated description"
    assert saved_project.due_date == "2027-04-10"
