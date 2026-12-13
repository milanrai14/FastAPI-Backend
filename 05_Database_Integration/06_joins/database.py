from sqlalchemy import create_engine
from models import Base
DATABASE_URL = "sqlite:///./joins.db"

engine = create_engine(
    DATABASE_URL, 
    echo=True
)

#Create database tables 
Base.metadata.create_all(bind=engine)
