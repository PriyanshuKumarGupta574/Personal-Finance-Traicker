from pydantic import BaseModel
from datetime import date
from typing import List


class ExpenseReportItem(BaseModel):
    id: int
    amount: float
    description: str | None
    date: date
    category_id: int
    tags: str | None

    class Config:
        from_attributes = True


class MonthlyReportResponse(BaseModel):
    year: int
    month: int
    total_spent: float
    expenses: List[ExpenseReportItem]


class YearlyReportResponse(BaseModel):
    year: int
    total_spent: float
    monthly_breakdown: dict[int, float]
