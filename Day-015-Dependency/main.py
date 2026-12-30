from fastapi import FastAPI, Depends, HTTPException, Header

app = FastAPI(title="Day 15 - Dependency Injection System API")

# Fake Database
users_db = {
    "rahul": {"name": "Rahul", "role": "admin"},
    "priya": {"name": "Priya", "role": "user"},
    "amit": {"name": "Amit", "role": "user"},
}

items_db = [
    {"id": 1, "name": "Laptop", "price": 55000},
    {"id": 2, "name": "Phone", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 3000},
    {"id": 4, "name": "Keyboard", "price": 1500},
    {"id": 5, "name": "Mouse", "price": 800},
]

# Dependency 1: Common Pagination Parameters
def pagination(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}

# Dependency 2: Get current user from header
def get_current_user(username: str = Header(default="rahul")):
    if username not in users_db:
        raise HTTPException(status_code=401, detail="Invalid user")
    return users_db[username]

# Dependency 3: Check if user is admin (depends on get_current_user)
def get_admin_user(user: dict = Depends(get_current_user)):
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Admin access required")
    return user

@app.get("/")
def home():
    return {"message": "Welcome to Dependency Injection API - Day 15"}

@app.get("/items")
def get_items(paging: dict = Depends(pagination)):
    skip = paging["skip"]
    limit = paging["limit"]
    return {"total": len(items_db), "items": items_db[skip:skip + limit]}

@app.get("/profile")
def get_profile(user: dict = Depends(get_current_user)):
    return {"message": "Your Profile ", "user": user}

@app.get("/admin/dashboard")
def get_admin_dashboard(admin: dict = Depends(get_admin_user)):
    return {"message": "Welcome Admin", "admin": admin, "total_users": len(users_db)}

@app.get("/admin/users")
def get_all_users(admin: dict = Depends(get_admin_user)):
    return {"users": users_db}