from decimal import Decimal

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.models.order import Order
from app.models.order_item import OrderItem
from app.models.pizza import Pizza
from app.models.user import User

from app.schemas.order import OrderCreate, OrderResponse, OrderStatusUpdate
from app.core.dependencies import require_role



router = APIRouter(
    prefix="/orders", tags=["Orders"]
)


ORDER_STATUS_TRANSITIONS = {
    "Pending": ["Confirmed", "Cancelled"],
    "Confirmed": ["Preparing", "Cancelled"],
    "Preparing": ["Out for Delivery"],
    "Out for Delivery": ["Delivered"],
    "Delivered": [],
    "Cancelled": []
}

@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(
    order_data: OrderCreate, db: Session = Depends(get_db),
    current_user: User = Depends(require_role("customer"))
):
    total_amount = Decimal("0.00")
    order_items_data = []

    # Validate pizzas and calculate total
    for item in order_data.items:
        pizza = db.query(Pizza).filter(Pizza.id == item.pizza_id).first()

        if pizza is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Pizza with ID {item.pizza_id} not found"
            )

        if not pizza.available:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=f"{pizza.name} is currently unavailable"
            )

        item_total = pizza.price * item.quantity
        total_amount += item_total

        order_items_data.append(
            OrderItem(
                pizza_id = pizza.id,
                quantity = item.quantity,
                unit_price = pizza.price
            )
        )

    try:
        # Create order
        new_order = Order(
            user_id = current_user.id,
            total_amount = total_amount,
            status = "Pending"
        )

        db.add(new_order)
        db.flush()  # sends the INSERT to the database within the current transaction and makes the generated order ID available. It does not commit the transaction.

        # Connect order items to the new order
        for order_item in order_items_data:
            order_item.order_id = new_order.id
            db.add(order_item)

        db.commit()
        db.refresh(new_order)

    except Exception:
        db.rollback()
        raise

    return new_order


@router.get("/", response_model=list[OrderResponse], status_code=status.HTTP_200_OK)
def get_my_orders(db: Session = Depends(get_db), current_user: User = Depends(require_role("customer"))):
    orders = db.query(Order).filter(Order.user_id == current_user.id).all()

    return orders


@router.get("/all", response_model=list[OrderResponse], status_code=status.HTTP_200_OK)
def get_all_orders(
    db: Session = Depends(get_db), current_user: User = Depends(require_role("staff", "admin"))
):

    print("Executing get_all_orders")
    orders = db.query(Order).all()

    return orders


@router.get("/{order_id}", response_model=OrderResponse, status_code=status.HTTP_200_OK)
def get_order_by_id(
    order_id: int, db: Session = Depends(get_db), current_user: User = Depends(require_role("customer"))
):
    order = db.query(Order).filter(
        Order.id == order_id, Order.user_id == current_user.id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    return order


@router.patch("/{order_id}/status", response_model=OrderResponse)
def update_order_status(
    order_id: int, status_data: OrderStatusUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("staff", "admin"))
):
    order = db.query(Order).filter(Order.id == order_id).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    allowed_statuses = ORDER_STATUS_TRANSITIONS[order.status]

    if status_data.status.value not in allowed_statuses:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Cannot change order status from {order.status} to {status_data.status.value}"
        )

    order.status = status_data.status.value  # Gets the actual string value from Enum

    db.commit()
    db.refresh(order)

    return order


@router.patch("/{order_id}/cancel", response_model=OrderResponse)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("customer"))
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user.id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Order not found"
        )

    if order.status not in ["Pending", "Confirmed"]:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Order cannot be cancelled because its current status is {order.status}"
        )

    order.status = "Cancelled"

    db.commit()
    db.refresh(order)

    return order