
# Project Tracker CLI

## Overview

Project Tracker is a Python command-line application that helps teams organize users, projects and tasks. It allows administrators to create users, assign projects, manage tasks and track their completion.

## Features

- Register and display users.
- Create projects and assign them to users.
- Add tasks to projects.
- Assign multiple contributors to tasks.
- Mark tasks as completed.
- Search projects by user ID.
- Store information locally using JSON files.
- Display information using Rich tables.

## Technologies Used

- Python 3.10+
- Pipenv
- Rich
- Pytest
- JSON
- Argparse

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Move into the project directory:

```bash
cd project-tracker
```

Install dependencies:

```bash
pipenv install
```

## Running the Application

Display available commands:

```bash
pipenv run python main.py --help
```

### Add a user

```bash
pipenv run python main.py add-user --name "Grace" --email "grace@gmail.com"
```

### List users

```bash
pipenv run python main.py list-users
```

### Add a project

```bash
pipenv run python main.py add-project --title "Student Portal" --description "A portal for students" --due-date "2027-02-15" --user-id 1
```

### List projects

```bash
pipenv run python main.py list-projects
```

### Edit a project

```bash
pipenv run python main.py edit-project --project-id 2 --title "Updated Portal" --description "Updated description" --due-date "2027-03-01"
```

### Search projects by user

```bash
pipenv run python main.py list-projects --user-id 1
```

### Add a task

```bash
pipenv run python main.py add-task --title "Design Login Page" --project-id 2 --contributors 1
```

### List tasks

```bash
pipenv run python main.py list-tasks
```

### Edit a task

```bash
pipenv run python main.py edit-task --task-id 3 --title "Updated Task" --contributors 1
```

### Complete a task

```bash
pipenv run python main.py complete-task --task-id 3
```

## Running Tests

Run the unit tests:

```bash
pipenv run pytest -v
```

## Data Storage

The application uses three JSON files:

- `storage/users.json`
- `storage/projects.json`
- `storage/tasks.json`

Data is saved locally and loaded when the application starts.

## Project Structure

```text
project-tracker/
├── main.py
├── Pipfile
├── Pipfile.lock
├── README.md
├── models/
├── services/
├── storage/
└── tests/
```

## Known Limitations

- Records are stored locally rather than in a database.
- Projects and tasks are identified using numeric IDs.
- The application currently provides basic editing and management functionality.

## Author

Developed as a Python project management CLI summative lab.
