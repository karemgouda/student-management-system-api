from fastapi import FastAPI

from app.api import students
from app.api.auth import router as auth_router


app = FastAPI(
    title="Student Management API",
    description="A professional student management system.",
    version="1.0.0"
)
@app.get("/")
def root():
    return {
        "message": "Student Management API is running"
    }

app.include_router(students.router) #We linked a set of endpoints
app.include_router(auth_router) #We linked a set of endpoints