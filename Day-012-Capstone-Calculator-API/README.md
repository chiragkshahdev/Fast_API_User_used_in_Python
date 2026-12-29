# Day 012 - Capstone: Calculator API

## Description
This is a Calculator API built with FastAPI. It performs basic 
arithmetic operations like addition, substraction, multiplication,
and division.

## Features
- Add two numbers
- substract two numbers
- multiply two numbers
- divide two numbers
- Validation for division by zero
- Validation for invalid operation
- Supports both GET and POST requests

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