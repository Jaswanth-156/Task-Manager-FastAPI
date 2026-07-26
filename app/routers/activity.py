from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_user
from datetime import datetime


router = APIRouter(
    prefix="/activity",
    tags=["Activity Logs"]
)


@router.get("/", response_model=list[schemas.ActivityLogResponse])
def get_all_activities(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.ActivityLog).all()

@router.get("/user/{user_id}", response_model=list[schemas.ActivityLogResponse])
def get_user_activities(
    user_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.ActivityLog).filter(
        models.ActivityLog.user_id == user_id
    ).all()


@router.get("/project/{project_id}",response_model=list[schemas.ActivityLogResponse])
def get_project_activities(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.ActivityLog).filter(
        models.ActivityLog.entity_type == "Task",
        models.ActivityLog.entity_id.in_(
            db.query(models.Task.id).filter(
                models.Task.project_id == project_id
            )
        )
    ).all()

@router.get("/action/{action}", response_model=list[schemas.ActivityLogResponse])
def get_activities_by_action(
    action: str,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.ActivityLog).filter(
        models.ActivityLog.action == action
    ).all()

@router.get("/date", response_model=list[schemas.ActivityLogResponse])
def get_activities_by_date(
    start_date: datetime,
    end_date: datetime,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.ActivityLog).filter(
        models.ActivityLog.created_at >= start_date,
        models.ActivityLog.created_at <= end_date
    ).all()