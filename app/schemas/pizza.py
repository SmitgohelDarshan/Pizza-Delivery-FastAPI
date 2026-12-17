from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a pizza
class PizzaCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    available: bool = True
    category_id: int = Field(gt=0)


# Schema for returning pizza details
class PizzaResponse(BaseModel):
    id: int
    name: str
    price: Decimal
    available: bool
    category_id: int

    model_config = ConfigDict(from_attributes=True)  # SQLAlchemy returns Python objects, not dictionaries.
    '''This configuration allows Pydantic to read attributes directly from SQLAlchemy objects and convert them into response schemas.'''


# Schema for updating a pizza
# class PizzaUpdate(BaseModel):
#     name: str = Field(min_length=2, max_length=100)
#     price: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
#     available: bool = True
#     category_id: int = Field(gt=0)
class PizzaUpdate(PizzaCreate):
    pass


class PizzaAvailabilityUpdate(BaseModel):
    available: bool
