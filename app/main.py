from fastapi import FastAPI

from .database import Base,engine
from app.routers import tasks,auth,project,notifications,activity,audit


app = FastAPI(
    title="Task Manager API",
    description="A simple API for managing tasks",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)
app.include_router(tasks.router)
app.include_router(auth.router)
app.include_router(project.router)
app.include_router(notifications.router)
app.include_router(activity.router)
app.include_router(audit.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Task Manager API!"}