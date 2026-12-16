
from app.services.student_service import create_student_service
from app.schemas.student import StudentCreate


def test_create_student_service_duplicate_email(
    test_database,
    registered_user
):
    student_data = StudentCreate(
        name="Ahmed",
        email="test@example.com",
        age=25
    )

    first_student = create_student_service(
        test_database,
        student_data
    )

    second_student = create_student_service(
        test_database,
        student_data
    )

    assert first_student is not None
    assert second_student is None

from app.services.student_service import update_student_service
from app.schemas.student import StudentUpdate


def test_update_student_service_not_found(test_database):
    student_data = StudentUpdate(
        name="Ahmed Updated"
    )

    result = update_student_service(
        test_database,
        student_id=99999,
        student_data=student_data
    )

    assert result is None
