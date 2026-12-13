"""
Autogenerate migration is an Alembic feature that automatically detects differences
between out SQLAlchemy models and the existing database shchema and generates a 
migration script.
"""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from models import Base  # If Base is defined in a separate module,
                         # import it from that module instead.

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)

    username: Mapped[str] = mapped_column(
        String(50)
    )

    #Email added to the User
    email: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True
    )
"""
Run this command in the terminal:
alembic revision --autogenerate -m "add email column"
"""