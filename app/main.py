from fastapi import FastAPI
from database import get_db
from models import create_table

app = FastAPI()
create_table()

@app.post("/tasks")
def create_task(data: dict):
    db = get_db()
    db.execute("INSERT INTO tasks (title, status) VALUES (?, ?)",
               (data["title"], "pending"))
    db.commit()
    return {"message": "Task created"}

@app.get("/tasks")
def get_tasks():
    db = get_db()
    return db.execute("SELECT * FROM tasks").fetchall()
