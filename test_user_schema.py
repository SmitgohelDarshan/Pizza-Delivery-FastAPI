from app.schemas.user import UserCreate

user = UserCreate(
    name="Smit",
    email="smit@example.com",
    password="mypassword123"
)

print(user)
print(user.model_dump(exclude={"password"}))