# Day 019 - Response Types API

Part of my **100 Days of FastAPI** challenge.

Today I learned that FastAPI can return more than just JSON. A single
app can serve JSON for machines, HTML for humans, and plain text when
nothing else is needed.

## Tech Stack
- Python
- Pydantic
- Uvicorn

## Endpoints

| Endpoint | Response Type | Description |
| --- | --- | --- |
| '/' | JSON | Home message with all response |

## How to Run
'''bash
pip install fastapi uvicorn
uvicorn main:app --reload

## Run Sever
uvicorn main:app --reload

## Open in Browser
http://127.0.0.1:8000/docs    

Example: (your port number in vs code it will show below right side and port number should be 4-digits.)