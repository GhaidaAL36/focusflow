# FocusFlow

FocusFlow is a simple FastAPI-based task management app that allows users to:

- Add tasks  
- Mark tasks as completed  
- View today’s tasks  
- See simple stats  
- Clear all tasks
```
focusflow/
├─ .gitignore # Git ignore file
├─ requirements.txt # Python dependencies
├─ run.py # Entry point for running the app
├─ app/
│ ├─ init.py
│ ├─ main.py # FastAPI app setup
│ ├─ routers/ # FastAPI routers (API endpoints)
│ │ ├─ tasks.py # Routes for task CRUD operations
│ │ └─ stats.py # Routes for app statistics
│ ├─ schemas/ # Pydantic models
│ │ └─ task.py # Task model
│ └─ services/ # Business logic
│ └─ facade.py # Functions for tasks operations
├─ tests/
│ ├─ init.py
│ ├─ test_facade.py # Unit tests for facade logic
│ └─ test_api.py # Integration tests for API endpoints
```
## Installation

1. Clone the repository:

```bash
git clone https://github.com/GhaidaAL36/focusflow
cd focusflow
```

2. Create and activate virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the App

```bash
python3 run.py
```

## Using the API

### Tasks
-Add Task: POST /tasks/

-Get All Tasks: GET /tasks/

-Get Today’s Tasks: GET /tasks/today

-Mark Task Completed: PUT /tasks/{task_id}/complete

-Delete Task: DELETE /tasks/{task_id}

-Clear All Tasks: DELETE /tasks/clear

### Stats
-Get Stats: GET /stats/
Returns total, completed, and pending tasks.

## Running Tests

```bash
pytest -v
```
