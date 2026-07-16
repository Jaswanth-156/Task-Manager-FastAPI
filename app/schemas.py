from pydantic import BaseModel,EmailStr

class TaskCreate(BaseModel):
    title:str
    description:str
    status:str

class TaskResponse(TaskCreate):
    id:int

    class Config:
        from_attributes=True

class UserCreate(BaseModel):
    full_name:str
    email:EmailStr
    password:str

class UserResponse(BaseModel):
    id:int
    full_name:str
    email:EmailStr
    class Config:
        from_attributes=True

class UserLogin(BaseModel):
    email:EmailStr
    password:str

class Token(BaseModel):
    access_token:str
    token_type:str
    
