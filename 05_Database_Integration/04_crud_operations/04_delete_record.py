"""
Delete Record is a database operation used to remove an existing record from a database
table. 
For example, an administrator can delete a user account from an application.

Important Methods
- session.get(): Finds the record.
- session.delete(): Marks the record for deletion.
- session.commit(): Applies the deletion permanently.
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
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    age: Mapped[int] = mapped_column(nullable=False)

Base.metadata.create_all(bind=engine)
SessionLocal = sessionmaker(bind=engine)

#Delete record 
def delete_user(user_id: int):
    with SessionLocal() as session:

        user = session.get(User, user_id)

        if user is None:
            print("User not found!")
            return
        session.delete(user)
        session.commit()

        print(f"User with ID {user_id} deleted successfully!")

if __name__ == "__main__":
    delete_user(1)
