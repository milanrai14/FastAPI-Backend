"""
A one-to-many relationship means one record in the first table can be associated with
multiple records in the second table, but each record in the second table belongs to one 
record in the first table.

Example: One department can have multiple employees, but each employee belongs to one 
department.
"""
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///one_to_many.db", echo=True)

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

    employees: Mapped[list['Employee']] = relationship(
        back_populates="department"
    )

class Employee(Base):
    __tablename__="employees"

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

    employee1 = Employee(name="Milan", department=department)
    employee2 = Employee(name="Ram", department=department)
    employee3 = Employee(name="Hari", department=department)

    session.add(department)
    session.commit()

    for employee in department.employees:
        print(employee.name)