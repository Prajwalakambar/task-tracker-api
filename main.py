from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Task Tracker API")

# In-memory storage (resets when the server restarts)
tasks_db = []
next_id = 1


# Defines the expected JSON structure for incoming requests
class TaskCreate(BaseModel):
    title: str
    priority: str = "medium"


# 1. Root health check
@app.get("/")
def read_root():
    return {"message": "Task Tracker API is running"}


# 2. Read all tasks
@app.get("/tasks")
def get_tasks():
    return {"count": len(tasks_db), "tasks": tasks_db}


# 3. Create a new task
@app.post("/tasks", status_code=201)
def create_task(task: TaskCreate):
    global next_id
    new_task = {
        "id": next_id,
        "title": task.title,
        "priority": task.priority,
        "completed": False,
    }
    tasks_db.append(new_task)
    next_id += 1
    return new_task


# 4. Update a task's status
@app.patch("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    for task in tasks_db:
        if task["id"] == task_id:
            task["completed"] = True
            return task
    raise HTTPException(status_code=404, detail="Task not found")


# 5. Delete a task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for index, task in enumerate(tasks_db):
        if task["id"] == task_id:
            tasks_db.pop(index)
            return {"deleted_id": task_id}
    raise HTTPException(status_code=404, detail="Task not found")