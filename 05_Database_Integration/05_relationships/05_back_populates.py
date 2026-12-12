"""
back_populates is used to establish a two-way relationship between two SQLAlchemy
models.
It means when you access a relationship from one model, you can access the 
connected model from the opposite direction.

Real-world example
A department has employees.
- From Department, we can access employees.
- From Employee, we can access its department.
"""

from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///back_populates.db", echo=True)

SessionLocal = sessionmaker(
    bind=engine,
    expire_on_commit=False
)


class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="department"
    )


class Employee(Base):
    __tablename__ = "employees"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    department_id: Mapped[int] = mapped_column(
        ForeignKey("departments.id")
    )

    department: Mapped["Department"] = relationship(
        back_populates="employees"
    )


Base.metadata.create_all(engine)


with SessionLocal() as session:

    department = Department(name="IT")

    employee = Employee(name="Milan")

    department.employees.append(employee)

    session.add(department)
    session.commit()

    print(employee.department.name)

    print(department.employees[0].name)