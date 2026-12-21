
import argparse
from rich.console import Console
from rich.table import Table

from services.tracker import Tracker

console = Console()
tracker = Tracker()


def show_users():
    table = Table(title="Registered Users")
    table.add_column("ID", style="cyan")
    table.add_column("Name")
    table.add_column("Email")

    for user in tracker.users:
        table.add_row(str(user.id), user.name, user.email)

    console.print(table)


def show_projects(user_id=None):
    table = Table(title="Projects")
    table.add_column("ID", style="cyan")
    table.add_column("Title")
    table.add_column("Description")
    table.add_column("Due Date")
    table.add_column("User ID")

    for project in tracker.projects:
        if user_id is None or project.user_id == user_id:
            table.add_row(
                str(project.id),
                project.title,
                project.description,
                project.due_date,
                str(project.user_id)
            )

    console.print(table)


def show_tasks(project_id=None):
    table = Table(title="Project Tasks")
    table.add_column("ID", style="cyan")
    table.add_column("Task")
    table.add_column("Project ID")
    table.add_column("Contributors")
    table.add_column("Status")

    for task in tracker.tasks:
        if project_id is None or task.project_id == project_id:
            table.add_row(
                str(task.id),
                task.name,
                str(task.project_id),
                ", ".join(map(str, task.assigned_to)),
                task.status
            )

    console.print(table)


def main():
    parser = argparse.ArgumentParser(
        description="Python Project Tracking System"
    )

    commands = parser.add_subparsers(dest="command", required=True)

    user = commands.add_parser("add-user")
    user.add_argument("--name", required=True)
    user.add_argument("--email", required=True)

    commands.add_parser("list-users")

    project = commands.add_parser("add-project")
    project.add_argument("--title", required=True)
    project.add_argument("--description", default="No description")
    project.add_argument("--due-date", required=True)
    project.add_argument("--user-id", type=int, required=True)

    list_projects = commands.add_parser("list-projects")
    list_projects.add_argument("--user-id", type=int)

    edit_project = commands.add_parser("edit-project")
    edit_project.add_argument("--project-id", type=int, required=True)
    edit_project.add_argument("--title")
    edit_project.add_argument("--description")
    edit_project.add_argument("--due-date")

    task = commands.add_parser("add-task")
    task.add_argument("--title", required=True)
    task.add_argument("--project-id", type=int, required=True)
    task.add_argument("--contributors", type=int, nargs="*", default=[])

    list_task = commands.add_parser("list-tasks")
    list_task.add_argument("--project-id", type=int)

    edit_task = commands.add_parser("edit-task")
    edit_task.add_argument("--task-id", type=int, required=True)
    edit_task.add_argument("--title")
    edit_task.add_argument("--contributors", type=int, nargs="*")

    complete = commands.add_parser("complete-task")
    complete.add_argument("--task-id", type=int, required=True)

    args = parser.parse_args()

    try:
        if args.command == "add-user":
            result = tracker.add_user(args.name, args.email)
            console.print(f"[green]User added: {result}[/green]")

        elif args.command == "list-users":
            show_users()

        elif args.command == "add-project":
            result = tracker.add_project(
                args.title, args.description, args.due_date, args.user_id
            )
            console.print(f"[green]Project added: {result}[/green]")

        elif args.command == "list-projects":
            show_projects(args.user_id)

        elif args.command == "edit-project":
            result = tracker.edit_project(
                args.project_id, args.title, args.description, args.due_date
            )
            console.print(f"[green]Project updated: {result}[/green]")

        elif args.command == "add-task":
            result = tracker.add_task(
                args.title, args.project_id, args.contributors
            )
            console.print(f"[green]Task added: {result}[/green]")

        elif args.command == "list-tasks":
            show_tasks(args.project_id)

        elif args.command == "edit-task":
            result = tracker.edit_task(
                args.task_id, args.title, args.contributors
            )
            console.print(f"[green]Task updated: {result}[/green]")

        elif args.command == "complete-task":
            result = tracker.complete_task(args.task_id)
            console.print(f"[green]Task completed: {result}[/green]")

    except ValueError as error:
        console.print(f"[red]Error: {error}[/red]")
    except OSError as error:
        console.print(f"[red]Storage error: {error}[/red]")


if __name__ == "__main__":
    main()

