from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.student import Student 
from app.models.user import User
from app.schemas.student import StudentCreate, StudentResponse, StudentUpdate
from app.services.student_service import create_student_service
from app.core.security import get_current_user_id , get_current_user , get_current_admin
from app.services.student_service import (
    get_students_service,
    get_student_service,
    create_student_service,
    update_student_service,
    delete_student_service,
)

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


@router.get("/", response_model=list[StudentResponse])
def get_students(
    db: Session = Depends(get_db),
    # current_user_id: str = Depends(get_current_user_id)
    current_user: User = Depends(get_current_user)
):
    return get_students_service(db)

@router.get("/{student_id}", response_model=StudentResponse)
def get_student(
    student_id: int,
    db: Session = Depends(get_db),
     current_user: User = Depends(get_current_user)
):
    student = get_student_service(db, student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student    

@router.post("/", response_model=StudentResponse, status_code=201)
def create_student(
    student_data: StudentCreate,
    db: Session = Depends(get_db),
     current_user: User = Depends(get_current_user)
):
    new_student = create_student_service(db, student_data)

    if new_student is None:
        raise HTTPException(
            status_code=409,
            detail="Email already exists"
        )

    return new_student
@router.patch("/{student_id}", response_model=StudentResponse)
def update_student(
    student_id: int,
    student_data: StudentUpdate,
    db: Session = Depends(get_db),
     current_user: User = Depends(get_current_user)
):
    updated_student = update_student_service(
        db,
        student_id,
        student_data
    )

    if updated_student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return updated_student

@router.delete("/{student_id}")
def delete_student(
    student_id: int,
    db: Session = Depends(get_db),
     current_user: User = Depends(get_current_admin)
):
    result = delete_student_service(db, student_id)

    if result is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {"message": "Student deleted successfully"}