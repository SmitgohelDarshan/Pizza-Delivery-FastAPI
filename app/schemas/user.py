from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Schema for user registration
class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# Schema for returning user details
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_active: bool
    role: str

    model_config = ConfigDict(from_attributes=True)  # SQLAlchemy returns Python objects, not dictionaries.
    '''This configuration allows Pydantic to read attributes directly from SQLAlchemy objects and convert them into response schemas.'''


# Schema for user login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Schema for JWT token response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str