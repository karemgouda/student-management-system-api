
import pytest
import uuid

from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db
from app.test_database import test_engine, TestSessionLocal

from app.models.student import Student
from app.models.user import User

from app.core.security import hash_password


@pytest.fixture
def sample_user():
    unique_id = uuid.uuid4().hex[:8]

    return {
        "username": f"fixture_{unique_id}",
        "email": f"fixture_{unique_id}@example.com",
        "password": "FixturePassword123"
    }


@pytest.fixture(autouse=True)
def test_database():

    Base.metadata.create_all(bind=test_engine)

    db = TestSessionLocal()

    def override_get_db():
        try:
            yield db
        finally:
            pass

    app.dependency_overrides[get_db] = override_get_db

    yield db

    app.dependency_overrides.clear()

    db.close()

    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def registered_user(test_database):

    user = User(
        username="testuser",
        email="testuser@example.com",
        hashed_password=hash_password("TestPassword123"),
        role="user"
    )

    test_database.add(user)
    test_database.commit()
    test_database.refresh(user)

    return user


@pytest.fixture
def client():
    return TestClient(app)
