from typing import List, Optional
from sqlmodel import create_engine, Session, select
from .models import Task

DB_URL = "sqlite:///tasks.db"
engine = create_engine(DB_URL, echo=False)

def init_db():
    from sqlmodel import SQLModel
    SQLModel.metadata.create_all(engine)

def add_task(title:str, description:Optional[str]=None) ->Task:
    with Session(engine) as session:
        task = Task(title=title, description=description)
        session.add(task)
        session.commit()
        session.refresh(task)
        return task
    
def list_tasks() ->List[Task]:
    with Session(engine) as session:
        statement = select(Task).order_by(Task.id)
        return session.exec(statement).all()
    
def delete_task(task_id:int)->bool:
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            return False
        session.delete(task)
        session.commit()
        return True


def clear_all_task() ->int:
    with Session(engine) as session:
        statement = select(Task)
        tasks = session.exec(statement).all()
        deleted = len(tasks)
        for t in tasks:
            session.delete(t)
        session.commit()
        return deleted