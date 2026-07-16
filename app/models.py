from sqlalchemy import Column,Integer,String,DateTime,ForeignKey
from .database import Base
from datetime import datetime
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    full_name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    hashed_password=Column(String,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow)

    tasks=relationship("Task",back_populates="owner")


class Task(Base):
    __tablename__="tasks"

    id= Column(Integer,primary_key=True,index=True)
    title= Column(String,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow)
    description=Column(String)
    status=Column(String,default="pending")

    user_id=Column(Integer,ForeignKey("users.id"))
    owner=relationship("User",back_populates="tasks")
