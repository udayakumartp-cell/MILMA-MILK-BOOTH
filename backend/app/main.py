from fastapi import FastAPI
from pydantic import BaseModel

from app.auth import login
from app.routers import products

app = FastAPI(
    title="Milma Booth Management System",
    version="1.0.0"
)

# Product API
app.include_router(products.router)


class LoginRequest(BaseModel):
    username: str
    password: str


@app.get("/")
def home():
    return {
        "application": "Milma Booth Management System",
        "status": "Running Successfully"
    }


@app.post("/login")
def login_user(data: LoginRequest):
    if login(data.username, data.password):
        return {
            "success": True,
            "message": "Login Successful"
        }

    return {
        "success": False,
        "message": "Invalid Username or Password"
    }