from decimal import Decimal

from sqlalchemy import Integer, Numeric, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )

    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id", ondelete="CASCADE"), nullable=False
    )

    pizza_id: Mapped[int] = mapped_column(
        ForeignKey("pizzas.id"), nullable=False
    )

    quantity: Mapped[int] = mapped_column(
        Integer, nullable=False
    )

    unit_price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    # Relationship with Order
    order: Mapped["Order"] = relationship(
        back_populates="order_items"
    )

    # Relationship with Pizza
    pizza: Mapped["Pizza"] = relationship(
        back_populates="order_items"
    )