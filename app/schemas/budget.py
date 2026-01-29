from pydantic import BaseModel

class BudgetCreate(BaseModel):
    category: str
    limit: float

class BudgetResponse(BudgetCreate):
    id: int

    class Config:
        from_attributes = True
