from sqlalchemy import Column, Integer, String, Text

from database.database import Base


class Cars(Base):
    __tablename__ = "cars"
    id = Column(Integer, primary_key=True, autoincrement=True, index=True)
    brand = Column(String, nullable=False)
    model = Column(String, nullable=False)
    color = Column(String, nullable=True)
    factory_year = Column(Integer, nullable=True)
    description = Column(Text, nullable=True)
