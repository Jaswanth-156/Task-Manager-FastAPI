from sqlalchemy.orm import session
from . import models,schemas 

def create_task(db:session,task:schemas.TaskCreate):
    db_task=models.Task(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

def get_tasks(db:session):
    return db.query(models.Task).all()

def update_task(db:session,task_id:int,task:schemas.TaskCreate):
    db_task=db.query(models.Task).filter(models.Task.id==task_id).first()

    if not db_task:
        return None
    
    db_task.title=task.title
    db_task.description=task.description
    db_task.status=task.status
    db.commit()
    db.refresh(db_task)
    return db_task

def delete_task(db:session,task_id:int):
    db_task=db.query(models.Task).filter(models.Task.id==task_id).first()
    if not db_task:
        return None
    
    db.delete(db_task)
    db.commit()
    return db_task