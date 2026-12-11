"""
Update Record is a database operation used to modify existing information in a database
table.
For example, if a user changes their name or email address, we update their existing 
record instead of creating another record.

Important methods
- session.get(): Retrieves a record using its primary key.
- session.commit(): Saves the updated changes.
- session.refresh(): Refreshes the object from the database.
"""
from sqlalchemy import String, create_engine
from sqlalchemy.orm import (DeclarativeBase, Mapped, mapped_column, sessionmaker)

engine = create_engine("sqlite:///./crud.db", echo=True)

class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(200), unique=True, nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)

Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(bind=engine, expire_on_commit=False)


# UPDATE RECORD
def update_user(user_id: int):
    with SessionLocal() as session:

        user = session.get(User, user_id)

        if user is None:
            print("User not found!")
            return

        # Update existing values
        user.name = "Milan Rai"
        user.email = "milan.rai@gmail.com"
        user.age = 23

        session.commit()
        session.refresh(user)

        print("User updated successfully!")
        print(user.id, user.name, user.email, user.age)


if __name__ == "__main__":
    update_user(1)
