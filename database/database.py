import asyncio
import os

from dotenv import load_dotenv
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

# gets all env files
load_dotenv()

DATABASE_URL = os.getenv("DATABASE")
"""
    We connect to the database using async functions,
    need to specify it on class_ method as async
    by default, sqlalchemy after a commit expires all the
    objects in session, maybe something to do w/
    the laziness
"""

engine = create_async_engine(DATABASE_URL)  
SessionLocal = async_sessionmaker(autoflush=False, 
                            bind=engine,
                            class_= AsyncSession, 
                            expire_on_commit=False)

Base = declarative_base()

"""
    The engine purposes is just to connect w/ the database. SqlAlchemy needs
    this connection to work with. Everytime i change my database, i need to get
    a session, i.e, i need to connect and modify or just read my database.
    This finally is necessary, because, if something locks my sessioh
    i have the guarantee that eventually it'll be closed.
"""


async def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        await session.close()
