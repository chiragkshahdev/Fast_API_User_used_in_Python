# Day 020 - MILESTONE 1: Marvel Universe API v1

First milestone of my 100 Days of FastAPI challenge. This project
combines everything I learned from Day 1 to Day 19 into one complete
API.

## Features
- HTML homepage + JSON API inthe same app
- Get all heroes and get hero by ID
- Add a new hero with POST and Pydantic validation
- Delete a hero
- Search heroes by team using query parameter
- Iron Man Suit Status endpoint
- Header parser endpoint
- Proper 404 error handling with HTTPException

## Endpoints
| Method | Endpoint | Description |
| --- | --- | --- |
| GET | '/' | HTML Homepage |
| GET | '/heroes' | All heroes in JSON |
| GET | '/heroes/{id}' | Single hero |
| POST | '/heroes' | Add new hero |
| DELETE | '/heroes/{id}' | Delete hero |
| GET | '/iron-man/suit' | Suit status |
| GET | '/whoami' | Read request header |

## How to Run
'''bash
pip install fastapi uvicorn
uvicorn main:app --reload

## Run Sever
uvicorn main:app --reload

## Open in Browser
http://127.0.0.1:8000/docs    

Example: (your port number in vs code it will show below right side and port number should be 4-digits.)