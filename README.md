# Task Manager API with Role-Based Access Control (RBAC)

## Project Overview

Task Manager API is a RESTful backend application built using **FastAPI**. It provides secure user authentication and authorization using **JWT (JSON Web Token)**. The application allows users to manage tasks while supporting **Project Management** with **Role-Based Access Control (RBAC)**.

Users are assigned one of the following roles:

- **Admin**
- **Member**

Admins can create, update, and delete projects, as well as add members to projects. Members can access only the resources they are authorized to use.

---

# Features

## Authentication

- User Registration
- User Login
- JWT Authentication
- Password Hashing using bcrypt
- Protected Routes
- Get Current Logged-in User

## Project Management

- Create Project
- View All Projects
- Update Project
- Delete Project
- Add Members to Projects
- View Project Members

## Task Management

- Create Task
- View All Tasks
- View Task by ID
- Update Task
- Delete Task
- User-specific Task Management

## Role-Based Access Control (RBAC)

### Admin

- Create Projects
- Update Projects
- Delete Projects
- Add Members to Projects

### Member

- View Projects
- View Project Members
- Manage their own assigned tasks
- Cannot create, update, or delete projects

---

# Tech Stack

- Python
- FastAPI
- SQLite
- SQLAlchemy ORM
- Pydantic
- Passlib (bcrypt)
- Python-Jose (JWT)
- Uvicorn

---

# Installation

## Clone the repository

```bash
git clone https://github.com/Jaswanth-156/Task-Manager-FastAPI.git
```

## Navigate to the project folder

```bash
cd Task-Manager-FastAPI
```

## Create a virtual environment

```bash
python -m venv .venv
```

## Activate the virtual environment

### Windows

```bash
.venv\Scripts\activate
```

### Linux / macOS

```bash
source .venv/bin/activate
```

## Install dependencies

```bash
pip install -r requirements.txt
```

---

# Run the Application

```bash
uvicorn app.main:app --reload
```

The application will start at:

```
http://127.0.0.1:8000
```

---

# API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

# API Endpoints

## Authentication

| Method | Endpoint       | Description                 |
| ------ | -------------- | --------------------------- |
| POST   | `/auth/signup` | Register a new user         |
| POST   | `/auth/login`  | Login and receive JWT token |
| GET    | `/auth/me`     | Get current logged-in user  |

---

## Projects

| Method | Endpoint                         | Description           |
| ------ | -------------------------------- | --------------------- |
| POST   | `/projects`                      | Create a new project  |
| GET    | `/projects`                      | View all projects     |
| PUT    | `/projects/{project_id}`         | Update a project      |
| DELETE | `/projects/{project_id}`         | Delete a project      |
| POST   | `/projects/members`              | Add member to project |
| GET    | `/projects/{project_id}/members` | View project members  |

---

## Tasks

| Method | Endpoint           | Description       |
| ------ | ------------------ | ----------------- |
| POST   | `/tasks`           | Create a new task |
| GET    | `/tasks`           | View all tasks    |
| GET    | `/tasks/{task_id}` | View task by ID   |
| PUT    | `/tasks/{task_id}` | Update a task     |
| DELETE | `/tasks/{task_id}` | Delete a task     |

---

# Authentication Flow

1. Register a new user using **POST /auth/signup**.
2. Login using **POST /auth/login**.
3. Receive a JWT Access Token.
4. Authorize using the token in Swagger.
5. Access protected endpoints.
6. Admin users can manage projects and project members.
7. Members have restricted access based on their role.

---

# Role-Based Access Control

| Action               | Admin | Member |
| -------------------- | :---: | :----: |
| Register/Login       |  ✅   |   ✅   |
| View Own Profile     |  ✅   |   ✅   |
| Create Project       |  ✅   |   ❌   |
| View Projects        |  ✅   |   ✅   |
| Update Project       |  ✅   |   ❌   |
| Delete Project       |  ✅   |   ❌   |
| Add Project Members  |  ✅   |   ❌   |
| View Project Members |  ✅   |   ✅   |
| Manage Own Tasks     |  ✅   |   ✅   |

---

# Project Structure

```
Task-Manager-FastAPI/
│
├── app/
│   ├── routers/
│   │   ├── auth.py
│   │   ├── project.py
│   │   └── tasks.py
│   │
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── main.py
│   ├── models.py
│   └── schemas.py
│
├── task_manager.db
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Testing

The project has been tested using Swagger UI.

### Authentication

- User Registration
- User Login
- JWT Authentication
- Get Current User

### Project APIs

- Create Project
- Get Projects
- Update Project
- Delete Project
- Add Project Members
- Get Project Members

### Task APIs

- Create Task
- View Tasks
- Update Task
- Delete Task

### RBAC

- Admin can create projects
- Admin can update projects
- Admin can delete projects
- Admin can add project members
- Member cannot create projects
- Member cannot update projects
- Member cannot delete projects
- Member cannot add project members

---

# Future Improvements

- Task Assignment to Project Members
- Project Search and Filtering
- Pagination
- Email Notifications
- Refresh Token Authentication
- Unit Testing
- Docker Support
- Deployment to Render/AWS

---

# Author

**Jaswanth Reddy**

---
