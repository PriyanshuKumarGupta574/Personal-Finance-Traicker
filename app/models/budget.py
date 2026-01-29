from sqlalchemy import Column, Integer, Float, String
from app.core.database import Base

class Budget(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True)
    category = Column(String, nullable=False)
    limit = Column(Float, nullable=False)
