# Day 015 - Dependency Injection (DI) System API

A Dependency Injection (DI) System API built using FastAPI 
as part of my 30 Days of FastAPI challenge.

## Features
- Common Pagination dependency
- Get current user dependency using Header
- Admin-only access dependency
- Sub-dependency (admin depends on current user)
- Proper 401 and 403 error handling

## Tech Stack
- Python
- FastAPI
- Uvicorn

## Installation

'''bash 
pip install fastapi uvicorn

## Run Sever
uvicorn main:app --reload

## Open in Browser
http://127.0.0.1:8000/docs    

Example: (your port number in vs code it will show below right side and port number should be 4-digits.)