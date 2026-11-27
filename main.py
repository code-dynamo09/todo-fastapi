

from fastapi import Depends, FastAPI, status, HTTPException
from typing import Optional, List
from pydantic import BaseModel
from dotenv import load_dotenv
from sqlalchemy.orm import Session
from models import TodoModel
from database import get_db, engine
from schemas import TodoCreateModel, TodoResponse

import os

load_dotenv()

app = FastAPI(title="FastAPI + MySQL Todo App")
todos = []

# Automatically create tables in MySQL if they don't exist
TodoModel.metadata.create_all(bind = engine)



class Todo(BaseModel):
    id: str
    title: str
    description: Optional[str] = None
    status: bool = False


@app.post("/todos/", response_model=TodoResponse, status_code=status.HTTP_201_CREATED)
async def create_todo(todo: TodoCreateModel, db: Session = Depends(get_db)):
    """
        todo.model_dump() converts the Pydantic request body into a dictionary:
        
        {
            "id": "1",
            "title": "Learn FastAPI",
            "description": "Build a todo API",
            "status": False
        }

        TodoModel(
            id="1",
            title="Learn FastAPI",
            description="Build a todo API",
            status=False
        )   

    """
    db_todo = TodoModel(**todo.model_dump())
    db.add(db_todo)
    db.commit()
    db.refresh(db_todo)
    return db_todo



@app.get("/todos/", response_model = List[TodoResponse])
async def get_todos(offset: int = 0, limit: int=100, db: Session = Depends(get_db)):
    return db.query(TodoModel).offset(offset).limit(limit).all()
    
@app.get("/todos/{todo_id}", response_model = TodoResponse)
async def get_todos_by_id(todo_id: str,  db: Session = Depends(get_db)):
    todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return todo


@app.delete("/todos/{todo_id}", response_model = TodoResponse)
async def delete_todos(todo_id: str,  db: Session = Depends(get_db)):
    db_todo = db.query(TodoModel).filter(TodoModel.id == todo_id).first()
    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")

    deleted_todo = TodoResponse.model_validate(db_todo)
    db.delete(db_todo)
    db.commit()
    return deleted_todo

@app.get("/")
async def root():
    return {"message": "Hello World"}


# @app.get("/todos/")
# async def get_todos() -> dict[str, object]:
#     return {
#         "status": "Success",
#         "data": todos
#     }

# @app.get("/todos/{todo_id}")
# async def get_todos_by_id(todo_id: str):
#     for todo in todos:
#         if todo.id == todo_id:
#             return {
#                 "status": "Success",
#                 "data": todo
#             }

#     return {
#         "status": "Error",
#         "data": "Not Found"
#     }

# @app.post("/todos")
# async def create_todo(todo: Todo):
#     todos.append(todo)
#     return {
#         "status": "Success",
#          "data": todos[-1]
#     }

# @app.delete("/todos/{todo_id}")
# async def delete_todo(todo_id: str):
#     for index, todo in enumerate(todos):
#         if todo.id == todo_id:
#             deleted_todo = todos.pop(index)
#             return {
#                 "status": "Success",
#                 "data": deleted_todo
#             }

#     return {
#         "status": "Error",
#         "data": "Todo with given id not found"
#     }

