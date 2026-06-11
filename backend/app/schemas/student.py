from pydantic import BaseModel
from datetime import date


class StudentCreate(BaseModel):

    registration_number: str

    first_name: str

    last_name: str

    email: str

    phone: str

    gender: str

    date_of_birth: date

    department: str

    year: int

    semester: int

    section: str

    address: str

    city: str

    state: str

    pincode: str

    guardian_name: str

    guardian_phone: str

    admission_date: date

    status: str


class StudentResponse(StudentCreate):

    id: int

    class Config:

        from_attributes = True