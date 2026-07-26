from sqlalchemy.orm import Session
from . import models,schemas 

from .services.notification_service import create_notification
from .services.activity_service import create_activity_log
from .services.audit_service import create_audit_log

def create_task(
    db: Session,
    task: schemas.TaskCreate,
    user_id: int
):
    project = db.query(models.Project).filter(
        models.Project.id == task.project_id
    ).first()

    if not project:
        return None

    db_task = models.Task(
        **task.model_dump(),
        user_id=user_id
    )

    db.add(db_task)
    db.commit()
    db.refresh(db_task)

    return db_task

def get_tasks(db:Session,current_user:models.User):
    if current_user.role in ["Admin","Manager"]:
        return db.query(models.Task).all()
    
    return db.query(models.Task).filter(
        models.Task.user_id == current_user.id
    ).all()

def get_task(db: Session, task_id: int, current_user:models.User):
    if current_user.role in ["Admin", "Manager"]:
        return db.query(models.Task).filter(
            models.Task.id == task_id
        ).first()
    
    return db.query(models.Task).filter(
        models.Task.id == task_id,
        models.Task.user_id == current_user.id
    ).first()

def update_task(
    db: Session,
    task_id: int,
    task: schemas.TaskCreate,
    current_user: models.User
):
    if current_user.role in ["Admin", "Manager"]:
        db_task = db.query(models.Task).filter(
            models.Task.id == task_id
        ).first()
    else:
        db_task = db.query(models.Task).filter(
            models.Task.id == task_id,
            models.Task.user_id == current_user.id
        ).first()

    if not db_task:
        return None


    old_status = db_task.status
    old_priority = db_task.priority
    old_description = db_task.description
    old_assigned_to = db_task.assigned_to
    old_due_date = db_task.due_date

    if current_user.role == "Member":
        db_task.status = task.status

        db.commit()
        db.refresh(db_task)

        if old_status != db_task.status:
            create_audit_log(
                db=db,
                entity_type="Task",
                entity_id=db_task.id,
                field_name="status",
                old_value=old_status,
                new_value=db_task.status,
                changed_by=current_user.id
            )

            create_activity_log(
                db=db,
                user_id=current_user.id,
                action="Task Status Changed",
                entity_type="Task",
                entity_id=db_task.id,
                description=f"Task '{db_task.title}' status changed from '{old_status}' to '{db_task.status}'."
            )

            if db_task.status.lower() == "completed" and db_task.assigned_to:
                create_notification(
                    db=db,
                    user_id=db_task.assigned_to,
                    title="Task Completed",
                    message=f"Task '{db_task.title}' has been completed."
                )

        return db_task

    db_task.title = task.title
    db_task.description = task.description
    db_task.status = task.status
    db_task.priority = task.priority
    db_task.due_date = task.due_date
    db_task.assigned_to = task.assigned_to
    db_task.project_id = task.project_id

    db.commit()
    db.refresh(db_task)

    if old_status != db_task.status:

        create_audit_log(
            db=db,
            entity_type="Task",
            entity_id=db_task.id,
            field_name="status",
            old_value=old_status,
            new_value=db_task.status,
            changed_by=current_user.id
        )

        create_activity_log(
            db=db,
            user_id=current_user.id,
            action="Task Status Changed",
            entity_type="Task",
            entity_id=db_task.id,
            description=f"Task '{db_task.title}' status changed from '{old_status}' to '{db_task.status}'."
        )

        if db_task.status.lower() == "completed" and db_task.assigned_to:
            create_notification(
                db=db,
                user_id=db_task.assigned_to,
                title="Task Completed",
                message=f"Task '{db_task.title}' has been completed."
            )

    if old_priority != db_task.priority:
        create_audit_log(
            db=db,
            entity_type="Task",
            entity_id=db_task.id,
            field_name="priority",
            old_value=old_priority,
            new_value=db_task.priority,
            changed_by=current_user.id
        )

    if old_description != db_task.description:
        create_audit_log(
            db=db,
            entity_type="Task",
            entity_id=db_task.id,
            field_name="description",
            old_value=old_description,
            new_value=db_task.description,
            changed_by=current_user.id
        )

    print("Old Assigned:", old_assigned_to)
    print("New Assigned:", db_task.assigned_to)

    if old_assigned_to != db_task.assigned_to:

        print("Task Reassigned Block Executed")

        create_activity_log(
            db=db,
            user_id=current_user.id,
            action="Task Assigned",
            entity_type="Task",
            entity_id=db_task.id,
            description=f"Task '{db_task.title}' assigned to user {db_task.assigned_to}."
        )

        create_notification(
            db=db,
            user_id=db_task.assigned_to,
            title="Task Reassigned" if old_assigned_to else "Task Assigned",
            message=f"Task '{db_task.title}' has been assigned to you."
        )

    if old_due_date != db_task.due_date and db_task.assigned_to:

        create_notification(
            db=db,
            user_id=db_task.assigned_to,
            title="Task Deadline Updated",
            message=f"Deadline for task '{db_task.title}' has been updated."
        )

    return db_task

def delete_task(
        db:Session,
        task_id:int,
        current_user: models.User
):
    if current_user.role in ["Admin","Manager"]:
        db_task=db.query(models.Task).filter(
            models.Task.id == task_id
        ).first()
    else:
        db_task=db.query(models.Task).filter(
        models.Task.id==task_id,
        models.Task.user_id==current_user.id
    ).first()
    if not db_task:
        return None
    
    db.delete(db_task)
    db.commit()
    return db_task