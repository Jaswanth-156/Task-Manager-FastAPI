# Notification & Activity Tracking System

## Project Overview

The Notification & Activity Tracking System is a FastAPI-based backend application that extends a Project Management System with Role-Based Access Control (RBAC), Notifications, Activity Logs, and Audit Trails.

The system allows Admins, Managers, and Members to manage projects and tasks securely while automatically tracking important events and maintaining a history of changes.

---

# Features

## Authentication

- JWT Authentication
- User Signup
- User Login
- Current User Profile

## Role-Based Access Control (RBAC)

- Admin
- Manager
- Member
- Permission-based API access

## Project Management

- Create Project
- View Projects
- Update Project
- Delete Project
- Add Members to Projects

## Task Management

- Create Task
- View Tasks
- Update Task
- Delete Task
- Assign Tasks to Users

---

# Activity Log System

The application automatically records important activities.

Tracked Activities:

- User Login
- Project Created
- Project Updated
- Project Deleted
- Task Created
- Task Assigned
- Task Status Changed
- Member Added to Project

Each activity stores:

- ID
- User ID
- Action
- Entity Type
- Entity ID
- Description
- Created At

---

# Notification System

Notifications are automatically generated when important events occur.

Supported Notifications:

- Task Assigned
- Task Reassigned
- Task Deadline Updated
- Task Completed
- Project Updated
- Member Added to Project

Each notification contains:

- ID
- User ID
- Title
- Message
- Read Status
- Created At

---

# Audit Trail

The system maintains a history of important changes.

Tracked Changes:

- Task Status
- Task Description
- Task Priority

Audit Log stores:

- Entity Type
- Entity ID
- Field Name
- Old Value
- New Value
- Changed By
- Changed At

---

# Background Tasks

FastAPI Background Tasks are used to process activity logging and notification generation after task creation, improving response handling and demonstrating asynchronous event processing.

---

# Technologies Used

- FastAPI
- Python
- SQLAlchemy ORM
- Pydantic
- JWT Authentication
- SQLite
- Alembic
- Uvicorn

---

# Project Structure

```
Task_Manager_RBAC/
│
├── alembic/
├── app/
│   ├── routers/
│   ├── services/
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   ├── auth.py
│   ├── database.py
│   └── main.py
│
├── requirements.txt
├── README.md
└── task_manager_new.db
```

---

# API Endpoints

## Authentication

| Method | Endpoint     |
| ------ | ------------ |
| POST   | /auth/signup |
| POST   | /auth/login  |
| GET    | /auth/me     |

---

## Projects

| Method | Endpoint         |
| ------ | ---------------- |
| POST   | /projects        |
| GET    | /projects        |
| PUT    | /projects/{id}   |
| DELETE | /projects/{id}   |
| POST   | /projects/member |

---

## Tasks

| Method | Endpoint    |
| ------ | ----------- |
| POST   | /tasks      |
| GET    | /tasks      |
| GET    | /tasks/{id} |
| PUT    | /tasks/{id} |
| DELETE | /tasks/{id} |

---

## Notifications

| Method | Endpoint                 |
| ------ | ------------------------ |
| GET    | /notifications           |
| GET    | /notifications/unread    |
| PUT    | /notifications/{id}/read |
| PUT    | /notifications/read-all  |
| DELETE | /notifications/{id}      |

---

## Activity Logs

| Method | Endpoint                  |
| ------ | ------------------------- |
| GET    | /activity                 |
| GET    | /activity/user/{id}       |
| GET    | /activity/project/{id}    |
| GET    | /activity/date            |
| GET    | /activity/action/{action} |

---

## Audit Logs

| Method | Endpoint                              |
| ------ | ------------------------------------- |
| GET    | /audit-logs                           |
| GET    | /audit-logs/{entity_type}/{entity_id} |

---

# Database Tables

- Users
- Projects
- Project Members
- Tasks
- Notifications
- Activity Logs
- Audit Logs

---

# Security

- JWT Authentication
- Password Hashing using Passlib
- Role-Based Authorization
- Protected APIs

---

# Testing

The application was tested using:

- Swagger UI
- Postman

All APIs were successfully verified.

---

# Future Improvements

- Email Notifications
- WebSocket Real-Time Notifications
- Notification Preferences
- Soft Delete
- CSV/PDF Export
- JWT Logout with Token Blacklisting

---

# Deliverables

- Source Code
- GitHub Repository
- Updated README
- Database Schema Diagram
- Swagger Documentation Screenshots
- Postman Collection

---

# Author

**Kaladi Jaswanth Reddy**

Backend Developer

FastAPI • SQLAlchemy • JWT • RBAC • Activity Tracking • Notifications
