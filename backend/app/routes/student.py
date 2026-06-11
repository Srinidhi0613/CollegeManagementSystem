from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import get_db

from app.models.student import Student

from app.schemas.student import StudentCreate
from app.schemas.student import StudentResponse


router = APIRouter()


@router.post("/", response_model=StudentResponse)
def create_student(
    student: StudentCreate,
    db: Session = Depends(get_db)
):

    new_student = Student(**student.model_dump())

    db.add(new_student)

    db.commit()

    db.refresh(new_student)

    return new_student


@router.get("/", response_model=list[StudentResponse])
def get_students(
    search: str = "",
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db)
):

    query = db.query(Student)

    if search:

        query = query.filter(
            Student.first_name.ilike(f"%{search}%")
        )

    column = getattr(Student, sort_by)

    if order == "desc":

        query = query.order_by(column.desc())

    else:

        query = query.order_by(column.asc())

    students = query.all()

    return students