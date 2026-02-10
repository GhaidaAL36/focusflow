import pytest
from datetime import date
from uuid import UUID
from app.services import facade
from app.schemas.task import Task

def setup_function():
    # Clear tasks before each test
    facade.clear_tasks()

def test_add_task():
    task = Task(title="Test Task")
    result = facade.add_task(task)
    
    assert result.title == "Test Task"
    assert result.completed == False
    assert result.date == date.today()

def test_mark_completed():
    task = Task(title="Complete Me")
    facade.add_task(task)

    # mark it completed
    facade.mark_completed(task.id)
    
    # check updated
    assert task.completed == True

def test_get_today_tasks():
    task = Task(title="Today Task")
    facade.add_task(task)

    tasks_today = facade.get_today_tasks()
    assert len(tasks_today) == 1
    assert tasks_today[0].id == task.id

def test_clear_tasks():
    task = Task(title="Clear Me")
    facade.add_task(task)
    facade.clear_tasks()
    assert len(facade.get_all_tasks()) == 0
