# API Documentation

## Base URL

http://127.0.0.1:8000

## Authentication

| Method | Endpoint     | Description                    |
| ------ | ------------ | ------------------------------ |
| POST   | /auth/signup | Register a new user            |
| POST   | /auth/login  | Login and generate JWT token   |
| GET    | /auth/me     | Get current authenticated user |

---

## Projects

| Method | Endpoint               | Description           |
| ------ | ---------------------- | --------------------- |
| POST   | /projects              | Create Project        |
| GET    | /projects              | View Projects         |
| PUT    | /projects/{project_id} | Update Project        |
| DELETE | /projects/{project_id} | Delete Project        |
| POST   | /projects/member       | Add Member to Project |

---

## Tasks

| Method | Endpoint         | Description |
| ------ | ---------------- | ----------- |
| POST   | /tasks           | Create Task |
| GET    | /tasks           | View Tasks  |
| GET    | /tasks/{task_id} | View Task   |
| PUT    | /tasks/{task_id} | Update Task |
| DELETE | /tasks/{task_id} | Delete Task |

---

## Notifications

| Method | Endpoint                 | Description                    |
| ------ | ------------------------ | ------------------------------ |
| GET    | /notifications           | View Notifications             |
| GET    | /notifications/unread    | View Unread Notifications      |
| PUT    | /notifications/{id}/read | Mark Notification as Read      |
| PUT    | /notifications/read-all  | Mark All Notifications as Read |
| DELETE | /notifications/{id}      | Delete Notification            |

---

## Activities

| Method | Endpoint                  | Description                 |
| ------ | ------------------------- | --------------------------- |
| GET    | /activity                 | View All Activities         |
| GET    | /activity/user/{id}       | View User Activities        |
| GET    | /activity/project/{id}    | View Project Activities     |
| GET    | /activity/date            | Filter Activities by Date   |
| GET    | /activity/action/{action} | Filter Activities by Action |

---

## Audit Logs

| Method | Endpoint                              | Description               |
| ------ | ------------------------------------- | ------------------------- |
| GET    | /audit-logs                           | View Audit Logs           |
| GET    | /audit-logs/{entity_type}/{entity_id} | View Entity Audit History |

---

## Security

- JWT Authentication
- OAuth2 Password Bearer Token
- Role-Based Access Control (RBAC)

---

## Technologies Used

- FastAPI
- SQLAlchemy ORM
- Pydantic
- JWT Authentication
- SQLite
- Background Tasks
