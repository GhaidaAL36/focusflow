from fastapi import APIRouter, Response
from app.schemas.task import Task
from app.services import facade
from uuid import UUID
from typing import List

router = APIRouter()

""" 
add task
"""

@router.post("/", response_model=Task)
def create_task(task: Task):
    return facade.add_task(task)

""" 
get tasks
"""

@router.get("/", response_model=List[Task])
def get_all():
    return facade.get_all_tasks()

@router.get("/today", response_model=List[Task])
def get_by_day():
    return facade.get_today_tasks()


""" 
edit task
"""

@router.put("/{task_id}/complete", response_model=Task)
def mark(task_id: UUID):
    return facade.mark_completed(task_id)

""" 
delete tasks
"""

@router.delete("/clear", response_model=dict)
def clear_all():
    return facade.clear_tasks()

@router.delete("/{task_id}", response_model=dict)
def delete_by_id(task_id: UUID):
    return facade.delete_task(task_id)
