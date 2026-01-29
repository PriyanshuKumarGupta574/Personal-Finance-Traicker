from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.core.database import SessionLocal
from app.models.category import Category
from app.schemas.category import CategoryCreate

router = APIRouter(prefix="/categories", tags=["Categories"])


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    new_cat = Category(**category.dict())
    db.add(new_cat)

    try:
        db.commit()
        db.refresh(new_cat)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail="Category with this name already exists"
        )

    return new_cat


