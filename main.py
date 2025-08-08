from typing import List
from fastapi import Depends, FastAPI, HTTPException
from crud import create_task, delete_task, read_task, read_tasks, update_task
from sqlalchemy.orm import Session
import database
import models
import schemas

app = FastAPI()

models.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/tasks/", response_model=schemas.TaskSchema)
def task_create(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    return create_task(db=db, task=task)

@app.get("/tasks/", response_model=List[schemas.TaskSchema])
def tasks_read(db: Session = Depends(get_db)):
    return read_tasks(db=db)

@app.get("/tasks/{task_id}", response_model=schemas.TaskSchema)
def task_read(task_id: int, db: Session = Depends(get_db)):
    task = read_task(db=db, task_id=task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=schemas.TaskSchema)
def task_update(task_id: int, task_data: schemas.TaskCreate, db: Session = Depends(get_db)):
    task = update_task(db=db, task_id=task_id, task_data=task_data)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.delete("/tasks/{task_id}")
def task_delete(task_id: int, db: Session = Depends(get_db)):
    success = delete_task(db=db, task_id=task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}
