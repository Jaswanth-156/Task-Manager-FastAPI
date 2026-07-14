# Task Manager API

A simple Task Manager REST API built using FastAPI.

## Features

- Create Task
- View All Tasks
- Update Task
- Delete Task

## Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy
- Pydantic

## Installation

```bash
git clone <repository-url>
cd Task_manager

python -m venv .venv

# Windows
.venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
uvicorn app.main:app --reload
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```
