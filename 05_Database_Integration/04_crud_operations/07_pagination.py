"""
Pagination is a technique used to divide a large collection of database records inot smaller
groups called pages.

Instead of retrieving thousands of records in one requestm the application retrieves a 
limited number of records per page.

Example: Suppose we have 100 users and want to display 10 users on each page.

Page	Records
1	     1–10
2	    11–20
3	    21–30
4	    31–40


Important methods
Method	    Definition
limit()	    Specifies the maximum number of records to retrieve.
offset()	Specifies how many records to skip.
order_by()	Sorts records before pagination.
count()	    Counts the number of matching records.

Pagination formula
Offset = (Page Number -1) * Page Size

For example:
- Page number = 3
- Page size = 10
(3-1)*10=20

The database skips the first 20 records and retrieves the next 10.
"""

from sqlalchemy import String, create_engine, select, func
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    sessionmaker
)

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

#Pagination
def get_users_paginated(page: int, page_size: int):
    if page < 1 or page_size < 1:
        raise ValueError("Page and Page_size must be positive")

    with SessionLocal() as session:

        #Calculate offset
        offset = (page - 1) * page_size

        #Count total users
        total_records = session.scalar(
            select(func.count()).select_from(User)
        )

        #Fetch records for requested page
        statement = (
            select(User)
            .order_by(User.id)
            .offset(offset)
            .limit(page_size)
        )

        users = session.scalars(statement).all()

        # Display results
        print("Current Page:", page)
        print("Page Size:", page_size)
        print("Total Records:", total_records)

        for user in users:
            print(user.id, user.name, user.email)

        total_pages = (total_records + page_size - 1) // page_size

        print("Total Pages:", total_pages)

if __name__ == "__main__":
    get_users_paginated(page=1, page_size=10)

"""
Explanation
1. page specifies which page the user wants.
2. page_size specifies how many records each page contains.
3. offset calculates how many records should be skipped.
4. func.count() calculates the total number of records.
5. limit() restricts the number of returned records.
6. order_by() ensures consistent ordering between pages.
"""