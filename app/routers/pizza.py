from fastapi import APIRouter, Query, HTTPException, status
from pydantic import BaseModel, Field
from typing import Annotated

# Create a pizza router
router = APIRouter(
    prefix="/pizzas", tags=["Pizzas"]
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


# GET: Retrieve all pizzas
# @router.get("/", status_code=status.HTTP_200_OK)
# def get_pizzas():
#     return list(pizzas.values())


# GET: Retrieve all pizzas or filter by name
@router.get("/", status_code=status.HTTP_200_OK)
def get_pizzas(
    name: Annotated[
        str | None,
        Query(
            min_length=1,
            max_length=50,
            description="Filter pizzas by name"
        )
    ] = None
):
    if name is not None:
        return [
            pizza for pizza in pizzas.values()
            if name.lower() in pizza["name"].lower()
        ]

    return list(pizzas.values())

# GET: Retrieve pizza by ID
@router.get("/{pizza_id}", status_code=status.HTTP_200_OK)
def get_pizza(pizza_id: int):
    if pizza_id not in pizzas:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pizza not found")

    return pizzas[pizza_id]

# POST: Create a new pizza
@router.post("/", status_code=status.HTTP_201_CREATED)
def create_pizza(pizza: PizzaCreate):
    new_id = max(pizzas.keys(), default=0) + 1

    new_pizza = {
        "id": new_id,
        **pizza.model_dump() # Convert the complete model into a dictionary
    }

    pizzas[new_id] = new_pizza

    return new_pizza

# PUT: Update an existing pizza
@router.put("/{pizza_id}", status_code=status.HTTP_200_OK)
def update_pizza(pizza_id: int, updated_pizza: PizzaCreate):
    if pizza_id not in pizzas:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pizza not found"
        )

    pizzas[pizza_id] = {
        "id": pizza_id,
        **updated_pizza.model_dump()
    }

    return pizzas[pizza_id]

# DELETE: Delete a pizza
@router.delete("/{pizza_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pizza(pizza_id: int):
    if pizza_id not in pizzas:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pizza not found"
        )

    del pizzas[pizza_id]

    return None

    # return {
    #         "message" : "Pizza deleted successfully",
    #         "pizza" : deleted_pizza
    #     }