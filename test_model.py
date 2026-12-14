from sqlalchemy.orm import configure_mappers

from app.database.connection import Base
from app.models import Pizza, Category, User, Order, OrderItem

# Verify model registration and relationship configuration
configure_mappers()

print("Registered tables:")
for table_name in Base.metadata.tables:
    print("-", table_name)

print("\nRelationships:")

for model in [Category, Pizza, User, Order, OrderItem]:
    print(f"\n{model.__name__}:")

    for relationship in model.__mapper__.relationships:
        print(
            f"  {relationship.key} "
            f"-> {relationship.mapper.class_.__name__}"
        )

print("\nAll models and relationships configured successfully!")