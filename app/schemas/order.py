from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from enum import Enum


# Input schema for each pizza in an order
class OrderItemCreate(BaseModel):
    pizza_id: int = Field(gt=0)
    quantity: int = Field(gt=0, le=50)


# Input schema for creating an order
class OrderCreate(BaseModel):
    items: list[OrderItemCreate] = Field(min_length=1, max_length=20)


# Response schema for individual order items
class OrderItemResponse(BaseModel):
    id: int
    pizza_id: int
    quantity: int
    unit_price: Decimal

    model_config = ConfigDict(from_attributes=True)


# Response schema for an order
class OrderResponse(BaseModel):
    id: int
    user_id: int
    total_amount: Decimal
    status: str
    order_items: list[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


class OrderStatus(str, Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    PREPARING = "Preparing"
    OUT_FOR_DELIVERY = "Out for Delivery"
    DELIVERED = "Delivered"
    CANCELLED = "Cancelled"


class OrderStatusUpdate(BaseModel):
    status: OrderStatus