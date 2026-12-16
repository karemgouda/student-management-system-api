# Student Management System API

A FastAPI + MySQL REST API featuring JWT authentication, role-based authorization, student CRUD operations, and a repository/service-layer architecture.

## Features
- User registration and login
- JWT bearer authentication
- Student CRUD endpoints
- Admin-only student deletion
- Repository and service layers
- Automated tests with pytest and a dedicated test database

## Tech Stack
Python, FastAPI, SQLAlchemy, MySQL, Pydantic, JWT, pytest.

## Setup
1. Create a virtual environment and install dependencies from `requirements.txt`.
2. Create application and test MySQL databases.
3. Copy `.env.example` to `.env` and set your own database URLs and a strong secret key.
4. Initialize tables with `python init_db.py`.
5. Run `uvicorn app.main:app --reload`.
6. Open `http://127.0.0.1:8000/docs` for Swagger UI.

Run tests with `pytest`. Tests create and drop tables in `TEST_DATABASE_URL`; use a dedicated test database. Never commit `.env`.

The source files are included in `student-management-system-api-source.zip`.