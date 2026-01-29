from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import SessionLocal
from app.models.expense import Expense
from app.models.category import Category
from app.schemas.expense import ExpenseCreate

router = APIRouter(prefix="/expenses", tags=["Expenses"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", status_code=status.HTTP_201_CREATED)
def add_expense(expense: ExpenseCreate, db: Session = Depends(get_db)):
    
    category = db.query(Category).filter(Category.id == expense.category_id).first()
    if not category:
        raise HTTPException(
            status_code=400,
            detail="Invalid category_id. Category does not exist."
        )

    new_expense = Expense(**expense.dict())
    db.add(new_expense)
    db.commit()
    db.refresh(new_expense)

    return new_expense



