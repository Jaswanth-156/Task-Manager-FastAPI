from sqlalchemy.orm import Session
from . import models,schemas 

def create_task(db:Session,task:schemas.TaskCreate,user_id:int):
    project = db.query(models.Project).filter(
        models.Project.id == task.project_id
    ).first()
    if not project:
        return None
    
    db_task=models.Task(**task.model_dump(),user_id=user_id)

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
        db:Session,
        task_id:int,
        task:schemas.TaskCreate,
        current_user:models.User
    ):
    if current_user.role in ["Admin","Manager"]:
        db_task = db.query(models.Task).filter(
            models.Task.id == task_id
        ).first()
    else:
        db_task=db.query(models.Task).filter(
            models.Task.id==task_id,
            models.Task.user_id == current_user.id
    ).first()

    if not db_task:
        return None
    if current_user.role=="Member":
        db_task.status = task.status

        db.commit()
        db.refresh(db_task)
        return db_task
    
    db_task.title=task.title
    db_task.description=task.description
    db_task.status=task.status
    db_task.priority=task.priority
    db_task.due_date=task.due_date
    db_task.assigned_to=task.assigned_to
    db_task.project_id=task.project_id

    db.commit()
    db.refresh(db_task)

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