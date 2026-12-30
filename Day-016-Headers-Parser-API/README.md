# Day 016 - Header Parser API

A Header Parser API built using FastAPI as a
part of my 30 Days of FastAPI Challenge.

## Features
- Get all request headers
- Get User-Agent header
- Get specific headers like Host and Accept-Language
- Read custom headers
- API Key check using header
- Echo headers with POST request
- Proper 400 and 401 error handling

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