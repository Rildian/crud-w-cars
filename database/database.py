import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# gets all env files
load_dotenv()

DATABASE_URL = os.getenv("DATABASE")
engine = create_engine(DATABASE_URL)  # its connects with the database
SessionLocal = sessionmaker(autoflush=False, bind=engine)

Base = declarative_base()

"""
    The engine purposes is just to connect w/ the database. SqlAlchemy needs
    this connection to work with. Everytime i change my database, i need to get
    a session, i.e, i need to connect and modify or just read my database.
    This finally is necessary, because, if something locks my sessioh, i have the
    guarantee that eventually it'll be closed.
"""


def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
