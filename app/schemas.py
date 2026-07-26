from datetime import datetime

from pydantic import BaseModel,EmailStr
from datetime import datetime

class TaskCreate(BaseModel):
    title:str
    description:str
    status:str
    priority: str = "Medium"
    due_date: datetime | None = None
    assigned_to: int | None = None
    project_id: int

class TaskResponse(TaskCreate):
    id:int

    class Config:
        from_attributes=True

class UserCreate(BaseModel):
    full_name:str
    email:EmailStr
    password:str
    role: str = "manager"

class UserResponse(BaseModel):
    id:int
    full_name:str
    email:EmailStr
    role:str
    
    class Config:
        from_attributes=True

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str
    
class ProjectCreate(BaseModel):
    name:str
    description:str

class ProjectResponse(BaseModel):
    id: int 
    name: str
    description: str
    created_by: int

    class Config:
        from_attributes = True

class ProjectMemberCreate(BaseModel):
    project_id: int
    user_id: int

class ProjectMemberResponse(BaseModel):
    id: int
    project_id: int
    user_id: int
    class Config:
        from_attributes = True


class NotificationResponse(BaseModel):
    id: int
    title: str
    message: str
    is_read:bool

    class Config:
        from_attributes = True

class NotificationRead(BaseModel):
    is_read: bool

class ActivityLogResponse(BaseModel):
    id: int
    user_id: int
    action: str
    entity_type: str
    entity_id: int
    description: str
    created_at: datetime

    class Config:
        from_attributes = True

class AuditLogResponse(BaseModel):
    id: int
    entity_type: str
    entity_id:int
    field_name:str
    old_value: str | None = None
    new_value: str | None = None
    changed_by: int
    changed_at: datetime

    class Config:
        from_attributes=True