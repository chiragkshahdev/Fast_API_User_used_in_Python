# Day 010 - API Router - Clean Router API

## Aim
To learn how to organize a FastAPI project cleanly using APIRouter.

## What I Learned
- What is APIRouter
- How to create seprate routers for Users and Products
- How to use prefix to avoid writing /users and /products again and again
- How to use tags to group APIs in Swagger UI
- How to connect routers to the main app using include_router()

## Theory
APIRouter is used to split a big FastAPI app into small, clean parts.
Instead of writing all routes in one place, we create seprate routers
for each feature like Users, Products, Orders, etc.
This makes the code clean, readable, and easy to maintain.

## Endpoints

### Home
- GET / - Welcome Message

### Users
- GET /users/ - Get all users
- POST /users/ - Create a new user
- GET /users/{user_id} - Get user by ID

### Products
- GET /products/ - Get all products
- POST /products/ - Create a new product
- GET /products/{product_id} - Get product by ID

## How to Run
'''bash
uvicorn main:app --reload