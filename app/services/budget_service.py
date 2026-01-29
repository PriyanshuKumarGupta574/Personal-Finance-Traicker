from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.expense import Expense
from app.models.budget import Budget


def budget_status(db: Session):
    results = []

    budgets = db.query(Budget).all()

    for budget in budgets:
        total_spent = db.query(func.sum(Expense.amount)).filter(
            Expense.tags.ilike(f"%{budget.category}%")
        ).scalar() or 0

        results.append({
            "category": budget.category,
            "limit": budget.limit,
            "spent": total_spent,
            "remaining": budget.limit - total_spent
        })

    return results
