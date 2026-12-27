from fastapi import FastAPI, HTTPException 
from pydantic import BaseModel

app = FastAPI()

class Task(BaseModel):
    title:str
    label:str = "personal"
    comment: str = ""
    done:bool = False

tasks = {}
next_id= 1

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

@app.put("/tasks/{id}")
def update_task_detail(id:int, task_title:str, task_comment:str, task_label:str):
    if id not in tasks:
        raise HTTPException(status_code=404 , detail = "task not found")
    tasks[id]["title"] = task_title
    tasks[id]["comment"] = task_comment
    tasks[id]["label"] = task_label
    return tasks[id]


@app.put("/tasks/{id}/status")
def update_status(id:int):
    if id not in tasks:
        raise HTTPException(status_code=404 , detail = "task not found")
    tasks[id]["done"] = not tasks[id]["done"]

@app.put("/tasks/{id}")
def update_task_due_time(id:int, task_title:str, task_comment:str, task_label:str):
    if id not in tasks:
        raise HTTPException(status_code=404 , detail = "task not found")
    tasks[id]["title"] = task_title
    tasks[id]["comment"] = task_comment
    tasks[id]["label"] = task_label
    return tasks[id]