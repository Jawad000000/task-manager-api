from fastapi import FastAPI, HTTPException, Response, Depends, APIRouter, status
from .. import schema, models
from sqlalchemy.orm import Session
from ..database import get_db
from sqlalchemy import select,delete



router = APIRouter()

@router.post("/task", status_code=status.HTTP_201_CREATED)
def create_task(task: schema.task, db:Session = Depends(get_db)):

    new_task = models.Task(**task.model_dump())
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return {"data": new_task}

@router.get("/task")
def get_task(db: Session = Depends(get_db)):
    stmt = select(models.Task)
    task = db.execute(stmt).scalar_one_or_none()
    return task

@router.get("/task/{id}")
def get_task(id:int, db: Session = Depends(get_db)):
    stmt = select(models.Task).where(models.Task.id==id)
    task = db.execute(stmt).scalar_one_or_none()
    return task

@router.delete("/task/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(id:int, db: Session = Depends(get_db)):
    stmt = delete(models.Task).where(models.Task.id==id)
    task = db.execute(stmt)

    if task.rowcount == 0:
        raise HTTPException(status_code=404, detail="Post not found")
    db.commit()

@router.put("/task/{id}")
def update_task(id:int, updated_task:schema.task, db: Session = Depends(get_db)):
    stmt = select(models.Task).where(models.Task.id==id)
    task = db.execute(stmt).scalar_one_or_none()

    if not task:
        raise HTTPException(status_code=404, detail="Post not found")
    
    task.title = updated_task.title
    task.description = updated_task.description
    task.priority = updated_task.priority

    db.commit()
    db.refresh(task)
    return {task}
