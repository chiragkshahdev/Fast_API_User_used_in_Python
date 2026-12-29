# Day 011 - Capstone: Todo API v1

## Descrription
This is a Todo API built with FastAPI as a part of the
Day 11 Capstone project. It combines concepts learned in
previous days, including field validation, request models,
and response models.

## Features
- Create a new todo
- Get all todos
- Get a todo by ID
- Update a todo
- Delete a todo
- Field Validation using pydantic
- Proper status codes and error handling

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn

## How to Run

Install dependencies:
'''bash
pip install fastapi uvicorn

## Run Sever
uvicorn main:app --reload

## Open in Browser
http://127.0.0.1:8000/docs    

Example: (your port number in vs code it will show below right side and port number should be 4-digits.)