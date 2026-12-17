from fastapi import FastAPI
from app.routers import pizza, user, order, category


app = FastAPI(
    title="Pizza Delivery API",
    description="Backend API for a Pizza Delivery Application",
    version="1.0.0"
)

app.include_router(pizza.router)
app.include_router(user.router)
app.include_router(category.router)
# app.include_router(order.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Pizza Delivery API!",
        "status": "Running"
    }