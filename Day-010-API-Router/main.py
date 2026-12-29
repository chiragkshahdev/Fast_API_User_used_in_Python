from fastapi import FastAPI, APIRouter
from pydantic import BaseModel

app = FastAPI(title="Day 010 - Clean Router API")

# ---------- Models ----------
class User(BaseModel):
    name: str
    email: str

class Product(BaseModel):
    name: str
    price: float

# ---------- User Router ----------
user_router = APIRouter(prefix="/users", tags=["Users"])
users = []

@user_router.get("/")
def get_users():
    return{"users": users}

@user_router.post("/")
def create_user(user: User):
    users.append(user)
    return{"message": "User created Successfully", "user": user}

@user_router.get("/{user_id}")
def get_user(user_id: int):
    if user_id < len(users):
        return users[user_id]
    return {"error": "User not Found"}

# ---------- Product Router ----------
product_router = APIRouter(prefix="/products", tags=["Products"])
products = []

@product_router.get("/")
def get_products():
    return {"products": products}

@product_router.post("/")
def create_product(product: Product):
    products.append(product)
    return {"message": "Product Created Succcessfully", "product": product}

@product_router.get("/{product_id}")
def get_product(product_id: int):
    if product_id < len(products):
        return products[product_id]
    return {"error": "Product not Found"}

# ---------- Home ----------
@app.get("/")
def home():
    return {"message": "Welcome to Clean Router API"}

# ---------- Connect Routers ----------
app.include_router(user_router)
app.include_router(product_router)
