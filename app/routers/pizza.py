from fastapi import APIRouter, Query, HTTPException, status, Depends
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.pizza import Pizza
from app.schemas.pizza import PizzaCreate, PizzaResponse, PizzaUpdate, PizzaAvailabilityUpdate
from app.core.dependencies import require_role
from app.models.user import User

from typing import Annotated, Optional

# Create a pizza router
router = APIRouter(
    prefix="/pizzas", tags=["Pizzas"]
)

# POST: Create a new pizza
@router.post("/", response_model=PizzaResponse, status_code=status.HTTP_201_CREATED)
def create_pizza(
    pizza_data: PizzaCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    # new_pizza = Pizza(
    #     name = pizza_data.name,
    #     price = pizza_data.price,
    #     available = pizza_data.available,
    #     category_id = pizza_data.category_id
    # )

    new_pizza = Pizza(**pizza_data.model_dump())

    db.add(new_pizza)
    db.commit()
    db.refresh(new_pizza)  # retrieves the generated value and updates the Python object.

    return new_pizza


# GET: Retrieve all pizzas or filter by name
@router.get("/", response_model=list[PizzaResponse], status_code=status.HTTP_200_OK)
def get_pizzas(
    name: Optional[str] = Query(default=None),
    category_id: Optional[int] = Query(default=None, gt=0),
    available: Optional[bool] = Query(default=None),
    db: Session = Depends(get_db)
):
    query = db.query(Pizza)

    # Filter by pizza name
    if name:
        query = query.filter(Pizza.name.ilike(f"%{name}%"))


    # Filter by category ID
    if category_id is not None:
        query = query.filter(Pizza.category_id == category_id)


    # Filter by availability
    if available is not None:
        query = query.filter(Pizza.available == available) 

    return query.all()


# GET: Retrieve a pizza by ID
@router.get("/{pizza_id}", response_model=PizzaResponse, status_code=status.HTTP_200_OK)
def get_pizza_by_id(pizza_id: int, db: Session = Depends(get_db)):
    pizza = db.query(Pizza).filter(Pizza.id == pizza_id).first()

    if pizza is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Pizza with ID {pizza_id} not found"
        )

    return pizza


# PUT: Update an existing pizza
@router.put("/{pizza_id}", response_model=PizzaUpdate, status_code=status.HTTP_200_OK)
def update_pizza(
    pizza_id: int, pizza_data: PizzaUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    pizza = db.query(Pizza).filter(Pizza.id == pizza_id).first()

    if pizza is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Pizza with ID {pizza_id} not found"
        )

    pizza.name = pizza_data.name
    pizza.price = pizza_data.price
    pizza.available = pizza_data.available
    pizza.category_id = pizza_data.category_id

    db.commit()
    db.refresh(pizza)

    return pizza



@router.patch("/{pizza_id}/availability", response_model=PizzaResponse, status_code=status.HTTP_200_OK)
def update_pizza_availability(
    pizza_id: int,
    availability_data: PizzaAvailabilityUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    pizza = db.query(Pizza).filter(Pizza.id == pizza_id).first()

    if pizza is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Pizza not found"
        )

    pizza.available = availability_data.available

    db.commit()
    db.refresh(pizza)

    return pizza


# DELETE: Delete a pizza by ID
@router.delete("/{pizza_id}", status_code=status.HTTP_200_OK)
def delete_pizza(
    pizza_id: int, db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))
):
    pizza = db.query(Pizza).filter(Pizza.id == pizza_id).first()

    if pizza is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Pizza with ID {pizza_id} not found"
        )

    db.delete(pizza)
    db.commit()

    return {
        "message": f"Pizza with ID {pizza_id} deleted successfully"
    }

# # Temporary in-memory data
# pizzas = {
#     1: {
#         "id": 1,
#         "name": "Margherita",
#         "price": 199.0,
#         "available": True
#     },
#     2: {
#         "id": 2,
#         "name": "Farmhouse",
#         "price": 299.0,
#         "available": True
#     }
# }

# # GET: Retrieve all pizzas
# # @router.get("/", status_code=status.HTTP_200_OK)
# # def get_pizzas():
# #     return list(pizzas.values())


# # GET: Retrieve all pizzas or filter by name
# @router.get("/", status_code=status.HTTP_200_OK)
# def get_pizzas(
#     name: Annotated[
#         str | None,
#         Query(
#             min_length=1,
#             max_length=50,
#             description="Filter pizzas by name"
#         )
#     ] = None
# ):
#     if name is not None:
#         return [
#             pizza for pizza in pizzas.values()
#             if name.lower() in pizza["name"].lower()
#         ]

#     return list(pizzas.values())

# # GET: Retrieve pizza by ID
# @router.get("/{pizza_id}", status_code=status.HTTP_200_OK)
# def get_pizza(pizza_id: int):
#     if pizza_id not in pizzas:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pizza not found")

#     return pizzas[pizza_id]

# # POST: Create a new pizza
# @router.post("/", status_code=status.HTTP_201_CREATED)
# def create_pizza(pizza: PizzaCreate):
#     new_id = max(pizzas.keys(), default=0) + 1

#     new_pizza = {
#         "id": new_id,
#         **pizza.model_dump() # Convert the complete model into a dictionary
#     }

#     pizzas[new_id] = new_pizza

#     return new_pizza

# # PUT: Update an existing pizza
# @router.put("/{pizza_id}", status_code=status.HTTP_200_OK)
# def update_pizza(pizza_id: int, updated_pizza: PizzaCreate):
#     if pizza_id not in pizzas:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Pizza not found"
#         )

#     pizzas[pizza_id] = {
#         "id": pizza_id,
#         **updated_pizza.model_dump()
#     }

#     return pizzas[pizza_id]

# # DELETE: Delete a pizza
# @router.delete("/{pizza_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_pizza(pizza_id: int):
#     if pizza_id not in pizzas:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail="Pizza not found"
#         )

#     del pizzas[pizza_id]

#     return None

#     # return {
#     #         "message" : "Pizza deleted successfully",
#     #         "pizza" : deleted_pizza
#     #     }