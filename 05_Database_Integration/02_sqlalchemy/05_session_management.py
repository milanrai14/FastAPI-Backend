"""
Session Management refers to controlling the lifecycle of a database session and managing database transactions.

A transaction is a group of database operations treated as a single logical unit.

The important session methods include:
Method      	Purpose
add()	        Adds an ORM object to the session.
add_all()	    Adds multiple objects to the session.
commit()	    Saves pending changes to the database.
rollback()	    Reverts uncommitted transaction changes.
flush()	        Sends pending changes to the database without committing.
refresh()	    Reloads an object from the database.
close()	        Closes the session.
"""

from sqlalchemy import create_engine, String
from sqlalchemy.orm import DeclarativeBase, Session, Mapped, mapped_column

#create engine 
engine = create_engine("sqlite:///company.db")

#Define base class 
class Base(DeclarativeBase): 
    pass

#Define User model
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))

#Create table 
Base.metadata.create_all(engine)

#Session management 
with Session(engine) as session: 
    try:
        #Create user object 
        user = User(name="Milan")

        #Add user to session
        session.add(user)

        #Save changes 
        session.commit()

        print("User inserted successfully")
    except Exception:
        #undo uncommited changes
        session.rollback()
        raise