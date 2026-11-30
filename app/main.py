from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Python CI/CD Demo",
    description="A simple Task Manager API",
    version="1.0.0"
)


# 1. Define the data models
class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None


class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    description: str | None = None
    completed: bool


class Task(BaseModel):
    id: int
    title: str
    description: str | None = None
    completed: bool = False


# 2. Temporary in-memory storage
tasks: dict[int, Task] = {}
next_task_id = 1


def reset_tasks():
    global next_task_id
    tasks.clear()
    next_task_id = 1



# 3. API endpoints
@app.get("/")
def root():
    return {"message": "Welcome to the Python CI/CD Demo!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


# CREATE
@app.post("/tasks", response_model=Task,
          status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate):
    global next_task_id

    new_task = Task(
        id=next_task_id,
        title=task.title,
        description=task.description
    )

    tasks[next_task_id] = new_task
    next_task_id += 1

    return new_task


# READ ALL
@app.get("/tasks", response_model=list[Task])
def get_tasks():
    return list(tasks.values())


# READ ONE
@app.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return tasks[task_id]


# UPDATE
@app.put("/tasks/{task_id}", response_model=Task)
def update_task(task_id: int, updated_task: TaskUpdate):
    if task_id not in tasks:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    task = Task(
        id=task_id,
        title=updated_task.title,
        description=updated_task.description,
        completed=updated_task.completed
    )

    tasks[task_id] = task

    return task


# DELETE
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    if task_id not in tasks:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    del tasks[task_id]

    return {"message": f"Task {task_id} deleted successfully"}
