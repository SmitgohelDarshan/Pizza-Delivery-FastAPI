from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="Pizza Delivery API",
    description="Backend API for a Pizza Delivery Application",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to Pizza Delivery API!",
        "status": "Running"
    }