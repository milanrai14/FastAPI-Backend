"""
A Session in SQLAlchemy is an object that manages interactions between Python ORM objects and the database.

It is used to perform database operations such as:
- Insert records.
- Retrieve records.
- Update records.
- Delete records.
- Commit transactions.
A session works with ORM models and manages changes to Python objects.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

#Create engine 
engine = create_engine("sqlite:///company.db")

#Create session
with Session(engine) as session:
    print("Databasae session created successfully!")