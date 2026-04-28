# Tiny Tasks

A simple Django task tracker for creating tasks, marking them complete, and deleting them.

## Features

- Add tasks with optional notes.
- Toggle tasks between open and complete.
- Delete tasks.
- Use the Django admin for basic task management.
- Includes focused tests for the main task flows.

## Quick Start

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open <http://127.0.0.1:8000>.

## Tests

```bash
python manage.py test
```

## Admin

Create a local admin user with:

```bash
python manage.py createsuperuser
```
