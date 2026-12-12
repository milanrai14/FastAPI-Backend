"""
Relationship loading determines when and how SQLAlchemy retrieves related records from the database.

For example:

When you retrieve a department, should SQLAlchemy retrieve its employees immediately, or should it wait until you access the employees attribute?

SQLAlchemy provides different loading strategies.

Types of relationship loading
Strategy	Definition
select	    Loads related data when the relationship is accessed
joined	    Loads related data using SQL JOIN
selectin	Loads related data using a separate SELECT with an IN condition
subquery	Loads related data using a subquery
raise	    Raises an error if unloaded relationship access would trigger SQL
noload	    Does not load related records
"""
from sqlalchemy import create_engine, ForeignKey, select
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker,
    selectinload,
    joinedload
)

engine = create_engine("sqlite:///loading.db", echo=True)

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
        back_populates="department",
        lazy="select"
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


# Insert data

with SessionLocal() as session:

    department = Department(name="IT")

    department.employees.extend([
        Employee(name="Milan"),
        Employee(name="Ram"),
        Employee(name="Hari")
    ])

    session.add(department)
    session.commit()


# Lazy loading

with SessionLocal() as session:

    department = session.get(Department, 1)

    # SQL query executes when employees are accessed
    for employee in department.employees:
        print(employee.name)


# Eager loading using selectinload

with SessionLocal() as session:

    statement = select(Department).options(
        selectinload(Department.employees)
    )

    departments = session.scalars(statement).all()

    for department in departments:
        for employee in department.employees:
            print(employee.name)


# Eager loading using joinedload

with SessionLocal() as session:

    statement = select(Department).options(
        joinedload(Department.employees)
    )

    departments = session.scalars(statement).unique().all()

    for department in departments:
        for employee in department.employees:
            print(employee.name)