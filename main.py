from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="MCP Sample API",
    description="A sample FastAPI application for MCP integration",
    version="0.1.0"
)


class Task(BaseModel):
    id: int
    title: str
    description: str
    completed: bool = False


# In-memory task storage
tasks_db: List[Task] = [
    Task(id=1, title="Setup MCP", description="Initialize MCP toolkit", completed=True),
    Task(id=2, title="Create FastAPI app", description="Build sample FastAPI application"),
]


@app.get("/")
async def root():
    """Root endpoint"""
    return {"message": "Welcome to MCP Sample API", "version": "0.1.0"}


@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/tasks", response_model=List[Task])
async def get_tasks():
    """Get all tasks"""
    return tasks_db


@app.get("/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """Get a specific task by ID"""
    task = next((t for t in tasks_db if t.id == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@app.post("/tasks", response_model=Task)
async def create_task(task: Task):
    """Create a new task"""
    if any(t.id == task.id for t in tasks_db):
        raise HTTPException(status_code=400, detail="Task ID already exists")
    tasks_db.append(task)
    return task


@app.put("/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, updated_task: Task):
    """Update a task"""
    task = next((t for t in tasks_db if t.id == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task.title = updated_task.title
    task.description = updated_task.description
    task.completed = updated_task.completed
    return task


@app.delete("/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    global tasks_db
    task = next((t for t in tasks_db if t.id == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    tasks_db = [t for t in tasks_db if t.id != task_id]
    return {"message": f"Task {task_id} deleted successfully"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
