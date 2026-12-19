from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Session
from pydantic_settings import BaseSettings, SettingsConfigDict

# 1. Load environment variables
class Settings(BaseSettings):
    DATABASE_URL: str
    
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = Settings()


# 2. Create database engine
engine = create_engine(
    settings.DATABASE_URL,
    echo=False # Prints generated SQL statements in your terminal.
)


# 3. Create session factory
SessionLocal = sessionmaker(
    bind=engine, # Connects sessions to our database engine.
    autoflush=False, # Doesn't automatically flush pending changes before every query.
    autocommit=False # Transactions must be explicitly committed.
)


# 4. Create Base class
class Base(DeclarativeBase): # All our SQLAlchemy models will inherit from this class.
    pass


# 5. Database dependency
def get_db():
    db = SessionLocal() # creates a new database session.

    try:
        yield db # provides that session to the API route.
    finally:
        db.close()

    '''
    A normal return ends the function immediately.
    A yield function can provide a value and then continue its cleanup logic after the dependent operation finishes.
    '''