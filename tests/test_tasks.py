
from models.task import Task
from services.tracker import Tracker


def test_create_task():
    task = Task("Build homepage", 1, [1])

    assert task.name == "Build homepage"
    assert task.project_id == 1
    assert task.status == "Pending"


def test_complete_task():
    task = Task("Build homepage", 1)
    task.complete()

    assert task.status == "Completed"


def test_add_task(tmp_path):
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
    task = tracker.add_task("Build homepage", project.id, [user.id])

    assert task.name == "Build homepage"
    assert task.id in project.tasks
    assert user.id in task.assigned_to
