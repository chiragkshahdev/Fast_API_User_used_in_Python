# Day 018 - Iron Man Suit Status API

Part of my **100 Days of FastAPI** challenge.
Theme: Marvel Special

## What I Built
An API to check the status, power level, and health of Iron Man suits, powered by JARVIS.

## Features 
- Get all Iron Man Suits
- Get a single suit by ID (mark-1, mark-3, mark-7, mark-42, mark-50, mark-85)
- Check suit health based on power level
- Update suit power and status
- 404 error handling for unknown suits

## Endpoints
| Methods | Endpoint | Description |
| --- | --- | --- |
| GET | / | Welcome Message |
| GET | /suits | List all suits |
| GET | /suits/{suit_id} | Get one suit |
| GET | /suits/{suit_id}/status | Check suit health |
| PUT | /suits/{suit_id} | Update power and status |

## How to Run
'''bash
pip install fastapi uvicorn
uvicorn main:app --reload

## Run Sever
uvicorn main:app --reload

## Open in Browser
http://127.0.0.1:8000/docs    

Example: (your port number in vs code it will show below right side and port number should be 4-digits.)