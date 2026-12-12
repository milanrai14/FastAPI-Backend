"""
A many-to-many relationship means multiple records in the first table can be associated
with multiple records in the second table.

Example: A student can enroll in multiple courses, and each course can have multiple students.
"""

from sqlalchemy import (
    create_engine, 
    ForeignKey, 
    Table, 
    Column, 
    Integer
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///many_to_many.db", echo=True)

SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass

# Association table

student_course = Table(
    "student_course",
    Base.metadata,

    Column(
        "student_id",
        ForeignKey("students.id"),
        primary_key=True
    ),

    Column(
        "course_id",
        ForeignKey("courses.id"),
        primary_key=True
    )
)


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    courses: Mapped[list["Course"]] = relationship(
        secondary=student_course,
        back_populates="students"
    )


class Course(Base):
    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]

    students: Mapped[list["Student"]] = relationship(
        secondary=student_course,
        back_populates="courses"
    )


Base.metadata.create_all(engine)


with SessionLocal() as session:

    student1 = Student(name="Milan")
    student2 = Student(name="Ram")

    course1 = Course(title="Python")
    course2 = Course(title="AI")

    student1.courses.append(course1)
    student1.courses.append(course2)

    student2.courses.append(course2)

    session.add_all([student1, student2])

    session.commit()

    for course in student1.courses:
        print(course.title)