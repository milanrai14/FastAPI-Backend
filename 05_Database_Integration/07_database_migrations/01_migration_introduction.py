"""
Database migration introduction explains why database schemas need to 
change over time and how migration tools manage those changes without loasing existing
data.
"""
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from alembic import op
import sqlalchemy as sa
class Base(DeclarativeBase):
    pass

#Without migrations
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str]


#We have to add new column in the users without alembic
class User(Base):
    __tablename__= "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str]
    email: Mapped[str]

"""
If you only change the Python model, the existing database table will not automatically
change.
"""

#With migrations
#Alembic generates a migration instruction similar to:

def upgrade():
    op.add_column(
        "users",
        sa.Column("email", sa.String(100), nullable=True)
    )


def downgrade():
    op.drop_column("users", "email")