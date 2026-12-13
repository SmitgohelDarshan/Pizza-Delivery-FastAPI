from fastapi import FastAPI, Query, HTTPException, status
from pydantic import BaseModel, Field
from typing import Annotated

app = FastAPI(
    title="Pizza Delivery API",
    description="Backend API for a Pizza Delivery Application",
    version="1.0.0"
)

# Temporary in-memory data
pizzas = {
    1: {
        "id": 1,
        "name": "Margherita",
        "price": 199.0,
        "available": True
    },
    2: {
        "id": 2,
        "name": "Farmhouse",
        "price": 299.0,
        "available": True
    }
}


# Pydantic model
class PizzaCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: float = Field(gt=0)
    available: bool = True


@app.get("/")
def home():
    return {
        "message": "Welcome to Pizza Delivery API!",
    }

#GET: Retrieve all pizzas
@app.get("/pizzas", status_code=status.HTTP_200_OK)
def get_pizzas():
    return list(pizzas.values())

#GET: Retrieve a single pizza
@app.get("/pizzas/{pizza_id}")
def get_pizza(pizza_id: int):
    if pizza_id not in pizzas:
        raise HTTPException(status_code=404, detail="Pizza not found")

    return pizzas[pizza_id]

@app.get("/pizza", status_code=status.HTTP_200_OK)
def get_pizzas(name: Annotated[
        str | None,
        Query(
            min_length=1,
            max_length=50,
            description="Filter pizzas by name",
        ),
    ] = None):
    if name:
        return [
            pizza for pizza in pizzas.values()
            if name.lower() in pizza["name"].lower()
        ]

    return list(pizzas.values())

#POST: Create a pizza
@app.post("/pizzas", status_code=status.HTTP_201_CREATED)
def create_pizza(pizza: PizzaCreate):
    new_id = max(pizzas.keys(), default=0) + 1

    new_pizza = {
        "id": new_id,
        **pizza.model_dump()
    }

    pizzas[new_id] = new_pizza

    return new_pizza

#PUT: Update a pizza
@app.put("/pizzas/{pizza_id}", status_code=status.HTTP_200_OK)
def update_pizza(pizza_id: int, updated_pizza: PizzaCreate):
    if pizza_id not in pizzas:
        raise HTTPException(status_code=404, detail="Pizza not found")

    pizzas[pizza_id] = {
        "id": pizza_id,
        **updated_pizza.model_dump()
    }

    return pizzas[pizza_id]

#DELETE: Delete a pizza
@app.delete("/pizzas/{pizza_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pizza(pizza_id: int):
    if pizza_id not in pizzas:
        raise HTTPException(status_code=404, detail="Pizza not found")

    deleted_pizza = pizzas.pop(pizza_id)

    return {
        "message" : "Pizza deleted successfully",
        "pizza" : deleted_pizza
    }