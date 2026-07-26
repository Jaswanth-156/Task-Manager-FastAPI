from sqlalchemy.orm import Session
from app.services.activity_service import create_activity_log
from app.services.notification_service import create_notification


def task_created_background(
    db: Session,
    task
):
    create_activity_log(
        db=db,
        user_id=task.user_id,
        action="Task Created",
        entity_type="Task",
        entity_id=task.id,
        description=f"Task '{task.title}' was created."
    )

    if task.assigned_to:

        create_activity_log(
            db=db,
            user_id=task.user_id,
            action="Task Assigned",
            entity_type="Task",
            entity_id=task.id,
            description=f"Task '{task.title}' assigned to user {task.assigned_to}."
        )

        create_notification(
            db=db,
            user_id=task.assigned_to,
            title="Task Assigned",
            message=f"You have been assigned the task: {task.title}"
        )