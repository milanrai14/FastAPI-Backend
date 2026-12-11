"""
A Unique Constraint ensures that a column or combination of columns cannot contain
duplicate values.

For example, two users should not have the same email address.
"""
from sqlalchemy import create_engine, String, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

engine = create_engine("sqlite:///company.db")

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(100))

    email: Mapped[str] = mapped_column(String(150))

    __table_args__ = (
        UniqueConstraint("email", name="uq_user_email"),
    )

Base.metadata.create_all(engine)

"""
- __table_args__: Provides additional table-level configuration.
- UniqueConstraint: Creates a uniqueness rule.
- "email": Specifies the column that must be unique.
- name: Gives the constraint a descriptive name.
"""

"""
email: Mapped[str] = mapped_column(
    String(150),
    unique=True
)
"""