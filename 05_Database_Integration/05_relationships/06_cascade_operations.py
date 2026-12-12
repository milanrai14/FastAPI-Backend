"""
Cascade operations mean when an operation is performed on a parent object, SQLAlchemy can automatically apply certain operations to its related child objects.

For example:

A department has multiple employees.

If a department is deleted, should its employees also be deleted?

Cascade configuration allows you to control this behavior.

Types of cascade operations
Cascade option	    Meaning
save-update	    Adding a parent can add related objects to the session
merge	        Merge operations propagate to related objects
delete      	Deleting a parent also deletes related objects
delete-orphan	Deletes a child when it is removed from its parent's relationship
refresh-expire	Refresh and expiration operations propagate
expunge	        Removing an object from the session propagates
"""
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///cascade.db", echo=True)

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
        cascade="all, delete-orphan"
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

    employee1 = Employee(name="Milan")
    employee2 = Employee(name="Ram")

    department.employees.extend([employee1, employee2])

    session.add(department)
    session.commit()

    # Delete the department
    session.delete(department)

    session.commit()