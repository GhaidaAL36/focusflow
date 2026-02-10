from fastapi import FastAPI
from fastapi import Request
from app.routers import tasks, stats

app = FastAPI()


app.include_router(tasks.router, prefix="/tasks", tags=["Tasks"])
app.include_router(stats.router, prefix="/stats", tags=["Stats"])

@app.get("/")
def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
