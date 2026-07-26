from fastapi import APIRouter,Depends,HTTPException,BackgroundTasks
from sqlalchemy.orm import Session

from ..database import get_db
from .. import crud,schemas,models
from ..auth import get_current_user

from ..services.background_service import task_created_background

router=APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)
    
@router.post("/", response_model=schemas.TaskResponse)
def create_task(
    task: schemas.TaskCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    if current_user.role not in ["Admin", "Manager"]:
        raise HTTPException(
            status_code=403,
            detail="Only Admin and Manager can create tasks"
        )

    db_task = crud.create_task(
        db=db,
        task=task,
        user_id=current_user.id
    )

    if not db_task:
        raise HTTPException(
            status_code=404,
            detail="Project not found"
        )

    background_tasks.add_task(
        task_created_background,
        db,
        db_task
    )

    return db_task

@router.get("/",response_model=list[schemas.TaskResponse])
def get_all_tasks(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    return crud.get_tasks(
        db,
        current_user
    )

@router.get("/{task_id}",response_model=schemas.TaskResponse) 
def get_task(
    task_id:int,
    db:Session=Depends(get_db),
    current_user: models.User=Depends(get_current_user)
):
    task = crud.get_task(
        db,
        task_id,
        current_user
    )
    if not task:
        raise HTTPException(
            status_code=404,
            detail="task not found"
        )
    return task

@router.put("/{task_id}",response_model=schemas.TaskResponse)
def update_task(
    task_id:int,
    task:schemas.TaskCreate,
    db:Session=Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    updated_task=crud.update_task(
        db,
        task_id,
        task,
        current_user
    )

    if not updated_task:
        raise HTTPException(status_code=404,detail="Task not found")
    return updated_task

@router.delete("/{task_id}",response_model=schemas.TaskResponse)
def delete_task(
    task_id:int,
    db:Session=Depends(get_db),
    current_user: models.User = Depends(get_current_user)
):
    deleted_task=crud.delete_task(
        db,
        task_id,
        current_user
    )

    if not deleted_task:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )
    return deleted_task