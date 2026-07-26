from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas
from app.auth import get_current_user

router = APIRouter(
    prefix="/audit-logs",
    tags=["Audit Logs"]
)

@router.get("/",response_model=list[schemas.AuditLogResponse])
def get_all_audit_logs(
    db:Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.AuditLog).all()

@router.get("/{entity_type}/{entity_id}", response_model=list[schemas.AuditLogResponse])
def get_entity_audit_logs(
    entity_type: str,
    entity_id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return db.query(models.AuditLog).filter(
        models.AuditLog.entity_type == entity_type,
        models.AuditLog.entity_id == entity_id
    ).all()