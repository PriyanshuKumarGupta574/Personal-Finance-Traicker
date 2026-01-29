from fastapi import FastAPI
from app.routers import expense, category, budget, report
from app.core.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Personal Finance Tracker")

app.include_router(category.router)
app.include_router(expense.router)
app.include_router(budget.router)
app.include_router(report.router)
