from fastapi.testclient import TestClient
from app.main import app
from app.core.security import create_access_token

# client = TestClient(app)


def test_root(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Student Management API is running"
    }




def test_get_students_with_token(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    response = client.get(
        "/students/",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 200


def test_register_user(client, sample_user):
    response = client.post(
        "/auth/register",
        json=sample_user
    )

    assert response.status_code == 201


def test_login_user(client, registered_user):
    login_data = {
        "email": "testuser@example.com",
        "password": "TestPassword123"
    }

    response = client.post(
        "/auth/login",
        json=login_data
    )

    assert response.status_code == 200

    data = response.json()

    assert "access_token" in data
    assert data["token_type"] == "bearer"


def test_login_wrong_password(client, registered_user):
    login_data = {
        "email": "testuser@example.com",
        "password": "WrongPassword123"
    }

    response = client.post(
        "/auth/login",
        json=login_data
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"


    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"
def test_login_unknown_email(client):
    login_data = {
        "email": "unknown@example.com",
        "password": "TestPassword123"
    }

    response = client.post(
        "/auth/login",
        json=login_data
    )

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"

    assert response.status_code == 401
    assert response.json()["detail"] == "Invalid email or password"

def test_delete_student_as_normal_user(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    headers = {"Authorization": f"Bearer {token}"}

    student_data = {
        "name": "Ahmed",
        "email": "normal_delete@example.com",
        "age": 22
    }

    create_response = client.post(
        "/students/",
        json=student_data,
        headers=headers
    )

    assert create_response.status_code == 201

    student_id = create_response.json()["id"]

    delete_response = client.delete(
        f"/students/{student_id}",
        headers=headers
    )

    assert delete_response.status_code == 403

def test_sample_user_fixture(sample_user):
    assert sample_user["username"].startswith("fixture_")
    assert sample_user["email"].endswith("@example.com")
    assert sample_user["password"] == "FixturePassword123"
def test_register_duplicate_email(client, registered_user):
    user_data = {
        "username": "another_user",
        "email": registered_user.email,
        "password": "AnotherPassword123"
    }

    response = client.post(
        "/auth/register",
        json=user_data
    )

    assert response.status_code == 409
def test_register_duplicate_username(client, registered_user):
    user_data = {
        "username": registered_user.username,
        "email": "different_email@example.com",
        "password": "AnotherPassword123"
    }

    response = client.post(
        "/auth/register",
        json=user_data
    )

    assert response.status_code == 409
def test_update_student_age(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    # إنشاء طالب
    student_data = {
        "name": "Ahmed",
        "email": "ahmed@example.com",
        "age": 22
    }

    create_response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert create_response.status_code == 201

    student_id = create_response.json()["id"]

    # تحديث العمر فقط
    update_response = client.patch(
        f"/students/{student_id}",
        json={"age": 25},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert update_response.status_code == 200

    updated_student = update_response.json()

    assert updated_student["age"] == 25
    assert updated_student["name"] == "Ahmed"
    assert updated_student["email"] == "ahmed@example.com"
def test_update_nonexistent_student(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    response = client.patch(
        "/students/9999",
        json={"age": 25},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 404
def test_delete_student_as_admin(client, test_database):
    from app.models.user import User
    from app.core.security import hash_password

    admin = User(
        username="admin_test",
        email="admin_test@example.com",
        hashed_password=hash_password("AdminPassword123"),
        role="admin"
    )

    test_database.add(admin)
    test_database.commit()
    test_database.refresh(admin)

    token = create_access_token(
        data={
            "sub": str(admin.id),
            "username": admin.username
        }
    )

    student_data = {
        "name": "Ahmed",
        "email": "delete_test@example.com",
        "age": 22
    }

    create_response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert create_response.status_code == 201

    student_id = create_response.json()["id"]

    delete_response = client.delete(
        f"/students/{student_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert delete_response.status_code == 200

    get_response = client.get(
        f"/students/{student_id}",
        headers={"Authorization": f"Bearer {token}"}
    )

    assert get_response.status_code == 404
def test_update_student_as_normal_user(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    headers = {"Authorization": f"Bearer {token}"}

    student_data = {
        "name": "Ahmed",
        "email": "normal_user_test@example.com",
        "age": 22
    }

    create_response = client.post(
        "/students/",
        json=student_data,
        headers=headers
    )

    assert create_response.status_code == 201

    student_id = create_response.json()["id"]

    update_response = client.patch(
        f"/students/{student_id}",
        json={"age": 25},
        headers=headers
    )

    assert update_response.status_code == 200
    assert update_response.json()["age"] == 25
def test_create_student_with_short_name(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    student_data = {
        "name": "Al",
        "email": "ali@example.com",
        "age": 22
    }

    response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422
def test_create_student_with_invalid_email(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    student_data = {
        "name": "Ahmed",
        "email": "ahmed123",
        "age": 22
    }

    response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422
def test_create_student_with_invalid_age(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    student_data = {
        "name": "Ahmed",
        "email": "ahmed_age@example.com",
        "age": 150
    }

    response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422
def test_create_student_with_zero_age(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    student_data = {
        "name": "Ahmed",
        "email": "zero_age@example.com",
        "age": 0
    }

    response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422
def test_create_student_with_hundred_age(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    student_data = {
        "name": "Ahmed",
        "email": "zero_age@example.com",
        "age": 100
    }

    response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 201
def test_create_student_with_one_hundred_age(client, registered_user):
    token = create_access_token(
        data={
            "sub": str(registered_user.id),
            "username": registered_user.username
        }
    )

    student_data = {
        "name": "Ahmed",
        "email": "zero_age@example.com",
        "age": 101
    }

    response = client.post(
        "/students/",
        json=student_data,
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 422