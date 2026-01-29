from pydantic import BaseModel
from datetime import date

class ExpenseCreate(BaseModel):
    amount: float
    description: str
    date: date
    category_id: int
    tags: str

class ExpenseResponse(ExpenseCreate):
    id: int

    class Config:
        from_attributes = True
