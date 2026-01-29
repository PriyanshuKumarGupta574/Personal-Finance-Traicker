from sqlalchemy.orm import Session
from sqlalchemy import extract, func
from app.models.expense import Expense



def get_monthly_report(db: Session, year: int, month: int):
    expenses = db.query(Expense).filter(
        extract("year", Expense.date) == year,
        extract("month", Expense.date) == month
    ).all()

    total = sum(e.amount for e in expenses)

    return expenses, total



def get_yearly_summary(db: Session, year: int):
    results = db.query(
        extract("month", Expense.date).label("month"),
        func.sum(Expense.amount).label("total")
    ).filter(
        extract("year", Expense.date) == year
    ).group_by(
        extract("month", Expense.date)
    ).order_by(
        extract("month", Expense.date)
    ).all()

    return {int(month): total for month, total in results}



def spending_trend(db: Session):
    results = db.query(
        extract("year", Expense.date).label("year"),
        extract("month", Expense.date).label("month"),
        func.sum(Expense.amount).label("total_spent")
    ).group_by(
        extract("year", Expense.date),
        extract("month", Expense.date)
    ).order_by(
        extract("year", Expense.date),
        extract("month", Expense.date)
    ).all()

    return [
        {
            "year": int(year),
            "month": int(month),
            "total_spent": total
        }
        for year, month, total in results
    ]



