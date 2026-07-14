from fastapi import FastAPI

from .database import Base,engine
from .routers import tasks

app = FastAPI(
    title="Task Manager API",
    description="A simple API for managing tasks",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)
app.include_router(tasks.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Task Manager API!"}