from sqlalchemy import Column, Integer, String
from database import Base


class Model(Base):
    __tablename__ = "model"

    idx = Column(Integer, primary_key=True, autoincrement=True)
    end_point = Column(String)
    key = Column(String)
    prom = Column(String)
    model = Column(String)