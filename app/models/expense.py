from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey
from app.core.database import Base

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True)
    amount = Column(Float, nullable=False)
    description = Column(String)
    date = Column(Date, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id"))
    tags = Column(String)
