from fastapi import APIRouter
from pydantic import BaseModel
from api import get_result_message
from database.taskservice import *

tasks_router = APIRouter(prefix="/task")

class TaskCreate(BaseModel):
    title: str
    description: str
    priority: str

class TaskUpdate(BaseModel):
    title: str
    description: str
    priority: str



@tasks_router.post("/add_task")
async def add_task_api(data: TaskCreate):
    task = create_task(data.title, data.description, data.priority)
    return get_result_message(task)

@tasks_router.get("/get_task")
async def get_task_api(task_id: int):
    tasks = get_task(task_id)
    return get_result_message(tasks)

@tasks_router.get("/get_tasks")
async def get_tasks_api():
    return get_result_message(get_all_tasks())


@tasks_router.put("/update_task")
async def update_task_api(task_id: int, data: TaskUpdate):
    result = update_task(
        task_id=task_id,
        title=data.title,
        description=data.description,
        priority=data.priority
    )
    return get_result_message(result)


@tasks_router.delete("/delete_task")
async def delete_task_api(task_id: int):
    result = delete_task(task_id)
    return get_result_message(result)


@tasks_router.post("/mark_done")
async def mark_done_api(task_id: int):
    result = mark_done(task_id)
    return get_result_message(result)


@tasks_router.post("/mark_undone")
async def mark_undone_api(task_id: int):
    result = mark_undone(task_id)
    return get_result_message(result)


@tasks_router.get('/get_by_status')
async def get_by_status_api(is_done: bool):
    result = get_by_status(is_done)
    return get_result_message(result)

@tasks_router.get('/get_by_priority')
async def get_by_priority_api(priority:str):
    result = get_by_priority(priority)
    return  get_result_message(result)

@tasks_router.delete('/clear_completed')
async def clear_completed_api():
    result = clear_completed()
    return get_result_message(result)

