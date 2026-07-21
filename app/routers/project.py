from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import schemas, models

from app.database import get_db
from app.auth import get_current_user


router = APIRouter(
    prefix="/projects",
    tags=["Projects"]
)
@router.post("/",response_model=schemas.ProjectResponse)
def create_project(
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db),
    Current_user: models.User = Depends(get_current_user)
):
    if Current_user.role not in [ "Admin","Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only Admin can create projects"
        )
    new_project = models.Project(
        name=project.name,
        description=project.description,
        created_by=Current_user.id
    )

    db.add(new_project)
    db.commit()
    db.refresh(new_project)

    return new_project

@router.get("/",response_model=list[schemas.ProjectResponse])
def get_projects(
    db: Session = Depends(get_db),
    Current_user: models.User = Depends(get_current_user)
):
    if Current_user.role in ["Admin","Manager"]:
        return db.query(models.Project).all()
    
    return(
        db.query(models.Project)
        .join(
            models.ProjectMember,
            models.Project.id == models.ProjectMember.project_id
        )
        .filter(models.ProjectMember.user_id == Current_user.id)
        .all()
    )

@router.get("/{project_id}",response_model=schemas.ProjectResponse)
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    Current_user: models.User = Depends(get_current_user)
):
    if Current_user.role in ["Admin", "Manager"]:
        project = db.query(models.Project).filter(
        models.Project.id == project_id
    ).first()
    else:
        project = (
        db.query(models.Project)
        .join(
            models.ProjectMember,
            models.Project.id == models.ProjectMember.project_id
        )
        .filter(
            models.Project.id == project_id,
            models.ProjectMember.user_id == Current_user.id
        )
        .first()
    )
    if not project:
        raise HTTPException(
            status_code=404,
            detail="project not found"
        )
    return project

@router.put("/{project_id}",response_model=schemas.ProjectResponse)
def update_project(
    project_id:int,
    project: schemas.ProjectCreate,
    db: Session = Depends(get_db),
    Current_user: models.User = Depends(get_current_user)
):
    if Current_user.role not in ["Admin","Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only Admin can update projects"
        )
    db_project = db.query(models.Project).filter(models.Project.id == project_id).first()

    if not db_project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    db_project.name=project.name
    db_project.description= project.description

    db.commit()
    db.refresh(db_project)

    return db_project

@router.delete("/{project_id}")
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    Current_user: models.User = Depends(get_current_user)
):
    if Current_user.role not in ["Admin","Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only Admin and Manager can delete projects"
        )
    db_project = db.query(models.Project).filter(models.Project.id == project_id).first()
    if not db_project:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )
    
    db.delete(db_project)
    db.commit()
    return {"message": "Project deleted successfully"}

@router.post("/members",response_model=schemas.ProjectMemberResponse)
def add_member(
    member:schemas.ProjectMemberCreate,
    db:Session = Depends(get_db),
    current_user: models.User= Depends(get_current_user)

):
    if current_user.role != "Admin":
        raise HTTPException(
            status_code=403,
            detail="Only admin can add project members"
        )
    new_member = models.ProjectMember(
        project_id = member.project_id,
        user_id = member.user_id
    )
    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member

@router.get("/{project_id}/members",response_model=list[schemas.ProjectMemberResponse])
def get_project_members(
    project_id:int,
    db: Session= Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    members = db.query(models.ProjectMember).filter(
        models.ProjectMember.project_id==project_id
    ).all()

    return members