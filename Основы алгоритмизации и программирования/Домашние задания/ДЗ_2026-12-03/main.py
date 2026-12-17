from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI()
tasks = []

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False

@app.get("/")
def root():
    return {"message":"Мой список задач"}

@app.post("/tasks", status_code=201)
def create(task: TaskCreate):
    tasks.append(task)
    return task

@app.get("/tasks")
def read():
    return tasks
