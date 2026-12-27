from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel
from datetime import date, timedelta

app = FastAPI()

class Task(BaseModel):
    title:str
    label:str = "personal"
    comment: str = ""
    done:bool = False
    due_date: date | None = None

tasks = {}
next_id= 1

class DueDateUpdate(BaseModel):
    new_date: str | None = None
    days: int | None = None

@app.get("/tasks")
def get_tasks():
    print(tasks)
    return list(tasks.values())

@app.get("/task/search")
def search(query:str):
    temp = []
    for i in list(tasks.values()):
        if query in i["title"]:
            temp.append(i)
        elif query in i["label"]:
            temp.append(i)
        elif query in i["comment"]:
                    temp.append(i)
    return temp

@app.get("/task/{id}")
def get_task(id: int):
    if id not in tasks:
        raise HTTPException(status_code=404 , detail = "task not found")
    return tasks[id]


@app.post("/task")
def create_task(task: Task):
    global next_id
    new_task = {
        "id" : next_id,
        **task.model_dump()
    }

    tasks[next_id]= new_task
    next_id +=1

    return new_task

@app.patch("/tasks/{id}")
def update_task_detail(id:int, task_title:str, task_comment:str, task_label:str):
    if id not in tasks:
        raise HTTPException(status_code=404 , detail = "task not found")
    tasks[id]["title"] = task_title
    tasks[id]["comment"] = task_comment
    tasks[id]["label"] = task_label
    return tasks[id]


@app.patch("/tasks/{id}/status")
def update_status(id:int):
    if id not in tasks:
        raise HTTPException(status_code=404 , detail = "task not found")
    tasks[id]["done"] = not tasks[id]["done"]

@app.patch("/tasks/{id}/due-date")
def update_due_date(id: int, data: DueDateUpdate):
    if id not in tasks:
        raise HTTPException(status_code=404, detail="task not found")

    if (data.new_date is None) == (data.days is None):
        raise HTTPException(status_code=400, detail="provide either new_date or days")

    if data.new_date is not None:
        try:
            month, day = map(int, data.new_date.split("-"))
            current_year = date.today().year
            tasks[id]["due_date"] = date(current_year, month, day)
        except ValueError:
            raise HTTPException(status_code=400, detail="invalid date")

    else:
        if tasks[id]["due_date"] is None:
            raise HTTPException(status_code=400, detail="task has no due date")

        tasks[id]["due_date"] += timedelta(days=data.days)

    return tasks[id]