from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session

from ..database import sessionLocal
from .. import crud,schemas

router=APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)

def get_db():
    db=sessionLocal()
    try:
        yield db
    finally:
        db.close()
    
@router.post("/",response_model=schemas.TaskResponse)
def create_task(task:schemas.TaskCreate,db:Session=Depends(get_db)):
    return crud.create_task(db,task)

@router.get("/",response_model=list[schemas.TaskResponse])
def get_tasks(db:Session=Depends(get_db)):
    return crud.get_tasks(db)

@router.put("/{task_id}",response_model=schemas.TaskResponse)
def update_task(task_id:int,task:schemas.TaskCreate,db:Session=Depends(get_db)):
    updated_task=crud.update_task(db,task_id,task)

    if not updated_task:
        raise HTTPException(status_code=404,detail="Task not found")
    return updated_task

@router.delete("/{task_id}",response_model=schemas.TaskResponse)
def delete_task(task_id:int,db:Session=Depends(get_db)):
    deleted_task=crud.delete_task(db,task_id)

    if not deleted_task:
        raise HTTPException(status_code=404,detail="Task not found")
    return deleted_task