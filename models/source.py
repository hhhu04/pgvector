from sqlalchemy import Column, Integer, String, ForeignKey
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import relationship
from database import Base


class Source(Base):
    __tablename__ = "source"

    idx = Column(Integer, primary_key=True, autoincrement=True)
    model_idx = Column(Integer, ForeignKey("model.idx"))
    name = Column(String)
    data = Column(Vector)
    
    model = relationship("Model", backref="sources")