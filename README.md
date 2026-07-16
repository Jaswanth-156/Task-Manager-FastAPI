# Task Manager API

## Project Overview

Task Manager API is a RESTful backend application built using FastAPI. It provides secure user authentication and authorization using JWT (JSON Web Token). Each authenticated user can create, view, update, and delete only their own tasks.

---

## Features

### Authentication

- User Registration
- User Login
- JWT Access Token
- Password Hashing using bcrypt
- Protected Routes
- Get Current Logged-in User

### Task Management

- Create Task
- View All Tasks
- View Task by ID
- Update Task
- Delete Task
- User-specific Task Management

---

## Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy ORM
- Pydantic
- Passlib (bcrypt)
- Python-Jose (JWT)
- Uvicorn

---

## Installation

Clone the repository

```bash
git clone https://github.com/Jaswanth-156/Task-Manager-FastAPI.git
```

Navigate to the project folder

```bash
cd Task-Manager-FastAPI
```

Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## API Endpoints

### Authentication

| Method | Endpoint       | Description                 |
| ------ | -------------- | --------------------------- |
| POST   | `/auth/signup` | Register a new user         |
| POST   | `/auth/login`  | Login and receive JWT token |
| GET    | `/auth/me`     | Get logged-in user details  |

### Tasks

| Method | Endpoint      | Description                         |
| ------ | ------------- | ----------------------------------- |
| POST   | `/tasks`      | Create a new task                   |
| GET    | `/tasks`      | Get all tasks of the logged-in user |
| GET    | `/tasks/{id}` | Get a specific task                 |
| PUT    | `/tasks/{id}` | Update a task                       |
| DELETE | `/tasks/{id}` | Delete a task                       |

---

## Authentication Flow

1. Register a new user using **POST /auth/signup**.
2. Login using **POST /auth/login**.
3. Receive a JWT access token.
4. Use the JWT token to access protected task endpoints.
5. Each user can access only their own tasks.

---

## Project Structure

```
Task_manager/
│
├── app/
│   ├── routers/
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── task_manager.db
├── requirements.txt
└── README.md
```

---

## Author

**Jaswanth Reddy**
