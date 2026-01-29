from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.schemas.report import MonthlyReportResponse
from app.services.report_service import (
    get_monthly_report,
    get_yearly_summary,
    spending_trend
)

router = APIRouter(prefix="/reports", tags=["Reports"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@router.get("/monthly", response_model=MonthlyReportResponse)
def monthly_report(year: int, month: int, db: Session = Depends(get_db)):
    expenses, total = get_monthly_report(db, year, month)

    return {
        "year": year,
        "month": month,
        "total_spent": total,
        "expenses": expenses
    }



@router.get("/yearly")
def yearly_report(year: int, db: Session = Depends(get_db)):
    monthly_breakdown = get_yearly_summary(db, year)

    return {
        "year": year,
        "total_spent": sum(monthly_breakdown.values()),
        "monthly_breakdown": monthly_breakdown
    }



@router.get("/trend")
def spending_trends(db: Session = Depends(get_db)):
    return spending_trend(db)






