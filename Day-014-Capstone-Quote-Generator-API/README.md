# Day 014 - Capstone: Quote Generator API

A Quote Generator API built using FastAPI as a part of my
30 Days of FastAPI Challenge.

## Features
- Get all quotes
- Get a random quote
- Get quotes by category
- Get a quote by ID
- Add a new quote
- Delete a quote
- Proper 404 error handling

## What I Learned
- How to build a Capstone API Project
- Using random module with FastAPI
- Filtering data by category
- path parameters and route ordering
- Request body using Pydantic BaseModel
- Error handling using HTTPException
- CRUD operations

## Tech Stack
- Python
- FastAPI
- Pydantic
- Uvicorn
- Random Module

## Installation

'''bash
pip install fastapi uvicorn

## Run Sever
uvicorn main:app --reload

## Open in Browser
http://127.0.0.1:8000/docs    

Example: (your port number in vs code it will show below right side and port number should be 4-digits.)