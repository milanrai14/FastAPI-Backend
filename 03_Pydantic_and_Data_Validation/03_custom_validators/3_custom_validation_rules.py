"""
Custom validation rules are application-specific conditions created to ensure
that submitted data follows business requirements.
"""

from pydantic import BaseModel, field_validator

class Employee(BaseModel):
    name: str
    age: int
    department: str

    @field_validator("age")
    @classmethod
    def validate_age(cls, value):
        if value < 18:
            raise ValueError(
                "Employee must be at least 18 years old"
            )

        if value > 65:
            raise ValueError(
                "Employee age cannot exceed 65"
            )

        return value

    @field_validator("department")
    @classmethod
    def validate_department(cls, value):
        allowed = ["IT", "HR", "Finance"]

        if value not in allowed:
            raise ValueError(
                "Invalid department"
            )

        return value

employee = Employee(
    name="Milan",
    age=22,
    department="IT"
)

print(employee)
