import pytest

from fastapi.testclient import TestClient
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database.connection import Base, get_db
from app.models import Category, Pizza, User, Order, OrderItem


# Load test database configuration
class TestSettings(BaseSettings):
    TEST_DATABASE_URL: str

    model_config = SettingsConfigDict(
        env_file=".env.test",
        extra="ignore"
    )


test_settings = TestSettings()

# Safety check: never run tests against the development database
test_url = make_url(test_settings.TEST_DATABASE_URL)

if test_url.database != "pizza_delivery_test_db":
    raise RuntimeError("Incorrect test database configured!")

# Create test engine
test_engine = create_engine(
    test_settings.TEST_DATABASE_URL,
    echo=False
)

TestingSessionLocal = sessionmaker(
    bind=test_engine,
    autoflush=False,
    autocommit=False
)


@pytest.fixture
def client():
    # Create fresh tables for each test
    Base.metadata.create_all(bind=test_engine)

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    # Replace application's database dependency
    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as test_client:
        yield test_client

    # Clean up after each test
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=test_engine)
