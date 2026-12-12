"""
A one-to-one relationship means one record in the first table is associated with only one
record in the second table, and vice versa.
"""

from sqlalchemy import create_engine, ForeignKey
from sqlalchemy.orm import (
    DeclarativeBase, 
    Mapped,
    mapped_column,
    relationship,
    sessionmaker
)

engine = create_engine("sqlite:///one_to_one.db", echo=True)

SessionLocal = sessionmaker(
    bind=engine, 
    expire_on_commit=False
)

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str]

    profile: Mapped['Profile'] = relationship(
        back_populates="user", 
        uselist=False
    ) #We declare profile inside User to access the associated profile directly from a user object.


class Profile(Base):
    __tablename__ = "profiles"

    id: Mapped[int] = mapped_column(primary_key=True)

    bio: Mapped[str]

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        unique=True
    )

    user: Mapped["User"] = relationship(
        back_populates="profile"
    )

Base.metadata.create_all(engine)

with SessionLocal() as session:
    user = User(username="milan")

    profile = Profile(
        bio= "AI and ML Developer",
        user=user
    )

    session.add(user)
    session.commit()

    print(user.profile.bio)
    print(profile.user.username)

"""
A one-to-one relationship is enforced by the unique foreign key constraint.
uselist=False controls the ORM attribute behavior; it does not independently enforce
uniqueness.
"""