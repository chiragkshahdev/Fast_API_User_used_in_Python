from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI(title="Todo API v1")

# In-memory database
todos = []
next_id = 1

# Request Model
class TodoCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=100, example="Learn FastAPI")
    description: Optional[str] = Field(None, max_length=300, example="Complete Day 11 Capstone")
    completed: bool = False

# Response Model
class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None 
    completed: bool

@app.get("/")
def home():
    return {"message": "Welcome to Todo API v1"}

# Create Todo
@app.post("/todos", response_model=TodoResponse, status_code=201)
def create_todo(todo: TodoCreate):
    global next_id
    new_todo = {
        "id": next_id,
        "title": todo.title,
        "description": todo.description,
        "completed": todo.completed
    }
    todos.append(new_todo)
    next_id += 1
    return new_todo

# Get All Todos
@app.get("/todos", response_model=list[TodoResponse])
def get_all_todos():
    return todos

# Get Todo by ID
@app.get("/todos/{todo_id}", response_model=TodoResponse)
def get_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            return todo
        raise HTTPException(status_code=404, detail="Todo not found")

# Update Todo
@app.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, updated_todo: TodoCreate):
    for todo in todos:
        if todo["id"] == todo_id:
            todo["title"] = update_todo.title
            todo["description"] = updated_todo.description
            todo["completed"] = updated_todo.completed
            return todo
        raise HTTPException(status_code=404, detail="Todo not found")

# Delete Todo
@app.delete("todos/{todo_id}")
def delete_todo(todo_id: int):
    for todo in todos:
        if todo["id"] == todo_id:
            todos.remove(todo)
            return {"message": "Todo deleted Successfully"}
        raise HTTPException(status_code=404, detail="Todo not found")                