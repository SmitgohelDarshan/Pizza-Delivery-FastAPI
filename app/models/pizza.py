from decimal import Decimal

from sqlalchemy import String, Integer, Numeric, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.connection import Base


class Pizza(Base):
    __tablename__ = "pizzas" # specifies the PostgreSQL table name. 
    

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, index=True
    )

    name: Mapped[str] = mapped_column(
        String(100), nullable=False
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(10, 2), nullable=False
    )

    available: Mapped[bool] = mapped_column(
        Boolean, default=True, nullable=False
    )

    # Foreign key to categories table
    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id"), nullable=False
    )

    # Relationship with Category
    category: Mapped["Category"] = relationship(
        back_populates="pizzas"
    )

    # One pizza can appear in multiple order items
    order_items: Mapped[list["OrderItem"]] = relationship(
        back_populates="pizza"
    )