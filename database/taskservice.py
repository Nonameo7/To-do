from database import get_db
from database.models import UserTask
from typing import List


def create_task(title: str, description: str, priority: str) -> UserTask:
    db = next(get_db())
    task = UserTask(
        title=title,
        description=description,
        priority=priority
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    return task


def get_task(task_id: int):
    db = next(get_db())
    return db.query(UserTask).filter_by(id=task_id).all()

def get_all_tasks():
    db = next(get_db())
    return db.query(UserTask).all()



def update_task(task_id: int, title: str, description: str, priority: str) -> bool:
    db = next(get_db())
    task = db.query(UserTask).filter_by(id=task_id).first()
    if not task:
        return False

    task.title = title
    task.description = description
    task.priority = priority
    db.commit()
    return True



def delete_task(task_id: int) -> bool:
    db = next(get_db())
    task = db.query(UserTask).filter_by(id=task_id).first()
    if not task:
        return False
    db.delete(task)
    db.commit()
    return True


def mark_done(task_id: int) -> bool:
    db = next(get_db())
    task = db.query(UserTask).filter_by(id=task_id).first()
    if not task:
        return False
    task.is_done = True
    db.commit()
    return True


def mark_undone(task_id: int) -> bool:
    db = next(get_db())
    task = db.query(UserTask).filter_by(id=task_id).first()
    if not task:
        return False
    task.is_done = False
    db.commit()
    return True

def get_by_status(is_done: bool) -> List[UserTask]:
    db = next(get_db())
    return db.query(UserTask).filter_by(is_done=is_done).all()

def get_by_priority(priority: str) -> List[UserTask]:
    db = next(get_db())
    return db.query(UserTask).filter_by(priority=priority).all()

def clear_completed() -> int:
    db =next(get_db())
    deleted = db.query(UserTask).filter_by(is_done = True).delete()
    db.commit()
    return deleted
