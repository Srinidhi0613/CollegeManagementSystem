from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Date

from app.database import Base


class Student(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)

    registration_number = Column(String, unique=True)

    first_name = Column(String)

    last_name = Column(String)

    email = Column(String, unique=True)

    phone = Column(String)

    gender = Column(String)

    date_of_birth = Column(Date)

    department = Column(String)

    year = Column(Integer)

    semester = Column(Integer)

    section = Column(String)

    address = Column(String)

    city = Column(String)

    state = Column(String)

    pincode = Column(String)

    guardian_name = Column(String)

    guardian_phone = Column(String)

    admission_date = Column(Date)

    status = Column(String)