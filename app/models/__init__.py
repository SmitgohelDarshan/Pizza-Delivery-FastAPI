'''
This is important. 
SQLAlchemy must know about our model classes when we eventually create metadata or run migrations.
'''
from app.models.category import Category
from app.models.pizza import Pizza
from app.models.user import User
from app.models.order import Order
from app.models.order_item import OrderItem

__all__ = ["Category", "Pizza", "User", "Order", "OrderItem"]