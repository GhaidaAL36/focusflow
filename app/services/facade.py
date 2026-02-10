"""
Logic of the app
"""
from datetime import date
from app.schemas.task import Task
from uuid import uuid4, UUID
from fastapi import HTTPException

tasks = []


""" 
==========
Tasks
==========
"""

# get tasks

def add_task(task: Task):
    tasks.append(task)
    return task

def get_all_tasks():
    return tasks

def get_today_tasks():
    today = date.today()
    return [task for task in tasks if task.date is not None and task.date == today]

# edit tasks

def mark_completed(task_id: UUID):
    global tasks
    for task in tasks:
        if task.id == task_id:
            task.completed = True
            return task
    raise HTTPException(status_code=404, detail="Task not found")

# delete tasks

def delete_task(task_id: UUID):
    global tasks
    org_len = len(tasks)
    tasks = [task for task in tasks if task.id != task_id]
    
    if len(tasks) == org_len:
        raise HTTPException(status_code=404, detail="Task not found")

    return {"msg": "Deleted"}

def clear_tasks():
    global tasks
    tasks = []
    return {"msg": "All tasks cleared"}



""" 
==========
stats
==========
"""

def stats():
    total = len(tasks)
    completed = len([task for task in tasks if task.completed])
    pending = total - completed
    return {"total": total, "completed": completed, "pending": pending}
