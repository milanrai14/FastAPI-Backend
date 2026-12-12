"""
Relationship configuration means customizing how SQLAlchemy manages relationships
between database models.

The relationship() function provides several configuration options to control how
related objects are accessed and managed.

Important relationship configuration options
Option	            Purpose
back_populates	    Connects relationships on both models
uselist	            Controls whether the result is a list or single object
cascade	            Controls operations on related objects
lazy	            Controls how related data is loaded
secondary	        Specifies an association table
order_by	        Defines the order of related records
primaryjoin	        Customizes the primary join condition
foreign_keys	    Specifies which foreign key to use
"""
from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship
)

engine = create_engine("sqlite:///configuration.db", echo=True)


class Base(DeclarativeBase):
    pass


class Department(Base):
    __tablename__ = "departments"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]

    employees: Mapped[list["Employee"]] = relationship(
        back_populates="department",
        order_by="Employee.name",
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