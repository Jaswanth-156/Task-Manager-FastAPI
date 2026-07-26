from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Boolean,Text
from .database import Base
from datetime import datetime
from sqlalchemy.orm import relationship

class User(Base):
    __tablename__="users"

    id=Column(Integer,primary_key=True,index=True)
    full_name=Column(String,nullable=False)
    email=Column(String,unique=True,nullable=False)
    hashed_password=Column(String,nullable=False)

    role = Column(String, default="Member")

    created_at=Column(DateTime,default=datetime.utcnow)

    tasks=relationship("Task",back_populates="owner",foreign_keys="Task.user_id")
    projects=relationship("Project",back_populates="creator")
    projects_joined = relationship("ProjectMember",back_populates="user")
    notifications = relationship("Notification",back_populates="user")
    activity_logs = relationship("ActivityLog",back_populates="user")

class Project(Base):
    __tablename__="projects"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    description = Column(String)
    created_at = Column(DateTime,default=datetime.utcnow)


    created_by = Column(Integer, ForeignKey("users.id"))

    creator =  relationship("User",back_populates="projects")
    members = relationship("ProjectMember",back_populates="project")
    tasks = relationship("Task",back_populates="project")
   
    
class Task(Base):
    __tablename__="tasks"

    id= Column(Integer,primary_key=True,index=True)
    title= Column(String,nullable=False)
    created_at=Column(DateTime,default=datetime.utcnow)
    description=Column(String)
    status=Column(String,default="pending")
    priority = Column(String,default="Medium")
    due_date = Column(DateTime,nullable=True)
    assigned_to = Column(Integer,ForeignKey("users.id"),nullable=True)
    project_id = Column(Integer,ForeignKey("projects.id"))

    user_id=Column(Integer,ForeignKey("users.id"))
    owner=relationship("User",back_populates="tasks",foreign_keys=[user_id])
    assigned_user = relationship("User",foreign_keys=[assigned_to])

    project = relationship("Project",back_populates="tasks")

class ProjectMember(Base):
    __tablename__="project_members"
    id = Column(Integer,primary_key=True,index=True)
    project_id = Column(Integer,ForeignKey("projects.id"))
    user_id = Column(Integer,ForeignKey("users.id"))
    project = relationship("Project",back_populates="members")
    user = relationship("User",back_populates="projects_joined")

class Notification(Base):
    __tablename__="notifications"

    id=Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.id"))

    title = Column(String, nullable=False)
    message = Column(String,nullable=False)
    is_read = Column(Boolean,default=False)

    created_at = Column(DateTime,default=datetime.utcnow)
    user=relationship("User",back_populates="notifications")
    
class ActivityLog(Base):
    __tablename__ = "activity_logs"

    id = Column(Integer,primary_key=True,index=True)
    user_id = Column(Integer,ForeignKey("users.id"))
    action = Column(String,nullable=False)
    entity_type = Column(String,nullable=False)
    entity_id = Column(Integer,nullable=False)
    description = Column(Text,nullable=False)
    created_at = Column(DateTime,default=datetime.utcnow)

    user = relationship("User",back_populates="activity_logs")

class AuditLog(Base):
    __tablename__ = "audit_logs"

    id=Column(Integer,primary_key=True,index=True)
    entity_type = Column(String,nullable=False)
    entity_id = Column(Integer, nullable=False)
    field_name = Column(String, nullable=False)
    old_value= Column(Text)
    new_value = Column(Text)
    changed_by = Column(Integer, ForeignKey("users.id"))
    changed_at= Column(DateTime,default=datetime.utcnow)

    User = relationship("User")