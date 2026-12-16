
from sqlalchemy.orm import Session

from app.models.student import Student


def get_all_students(db: Session):
    return db.query(Student).all()


def get_student_by_id(db: Session, student_id: int):
    return db.query(Student).filter(
        Student.id == student_id
    ).first()
def get_student_by_email(db: Session, email: str):
    return db.query(Student).filter(
        Student.email == email
    ).first()
def create_student(db: Session, student_data):
    new_student = Student(
        name=student_data.name,
        email=student_data.email,
        age=student_data.age
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return new_student
def update_student(db: Session, student: Student, update_data: dict):
    for key, value in update_data.items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return student
def delete_student(db: Session, student: Student):
    db.delete(student)
    db.commit()

    return True