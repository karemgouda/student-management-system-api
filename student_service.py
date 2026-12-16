from sqlalchemy.orm import Session

from app.repositories.student_repository import (
    get_all_students,
    get_student_by_id,
    get_student_by_email,
    create_student,
    update_student,
    delete_student,
)


def get_students_service(db: Session):
    return get_all_students(db)


def get_student_service(db: Session, student_id: int):
    student = get_student_by_id(db, student_id)

    if student is None:
        return None

    return student


def create_student_service(db: Session, student_data):
    existing_student = get_student_by_email(
        db,
        student_data.email
    )

    if existing_student:
        return None

    return create_student(db, student_data)
def update_student_service(
    db: Session,
    student_id: int,
    student_data
):
    student = get_student_by_id(db, student_id)

    if student is None:
        return None

    update_data = student_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )

    return update_student(db, student, update_data)

def delete_student_service(db: Session, student_id: int):
    student = get_student_by_id(db, student_id)

    if student is None:
        return None

    return delete_student(db, student)