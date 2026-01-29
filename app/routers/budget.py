from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.core.database import SessionLocal
from app.models.budget import Budget
from app.models.expense import Expense
from app.schemas.budget import BudgetCreate

router = APIRouter(prefix="/budgets", tags=["Budgets"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.post("/")
def create_budget(budget: BudgetCreate, db: Session = Depends(get_db)):
    new_budget = Budget(**budget.dict())
    db.add(new_budget)
    db.commit()
    db.refresh(new_budget)
    return new_budget



@router.get("/status")
def get_budget_status(db: Session = Depends(get_db)):
    budgets = db.query(Budget).all()
    response = []

    for budget in budgets:
        total_spent = db.query(func.sum(Expense.amount)).filter(
            Expense.tags.ilike(f"%{budget.category}%")
        ).scalar() or 0

        response.append({
            "category": budget.category,
            "limit": budget.limit,
            "spent": total_spent,
            "remaining": budget.limit - total_spent
        })

    return response


