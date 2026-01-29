📊 Personal Finance Tracker – Backend API

A backend service built using FastAPI and PostgreSQL to manage personal expenses, budgets, and financial reports.
This project is designed for backend assessment purposes and is tested using Postman / Swagger, with no frontend.

🚀 Tech Stack

Python 3.10+

FastAPI

PostgreSQL

SQLAlchemy ORM

Pydantic

Uvicorn

Swagger UI



✅ 2. Budget Creation & Monitoring

Create budgets per category

Monitor:

Total spent

Remaining budget

Prevents budget mismatch issues


✅ 3. Monthly & Yearly Financial Summaries

Monthly expense summary

Yearly aggregated summary

Month-wise breakdown for yearly reports


✅ 4. Spending Trend Analysis

Month-over-month spending trends

Ready for visualization (charts/graphs in future frontend)

🗂️ Project Structure
personal_finance_tracker/
│
├── app/
│   ├── main.py
│   ├── core/
│   │   ├── database.py
│   │   └── config.py
│   │
│   ├── models/
│   │   ├── category.py
│   │   ├── expense.py
│   │   ├── budget.py
│   │   └── __init__.py
│   │
│   ├── schemas/
│   │   ├── category.py
│   │   ├── expense.py
│   │   ├── budget.py
│   │   └── report.py
│   │
│   ├── routers/
│   │   ├── category.py
│   │   ├── expense.py
│   │   ├── budget.py
│   │   └── report.py
│   │
│   ├── services/
│   │   └── report_service.py
│   │
│   └── __init__.py
│
├── .env
├── requirements.txt
└── README.md

⚙️ Setup Instructions
1️⃣ Clone / Create Project
git clone <repo-url>
cd personal_finance_tracker

2️⃣ Create & Activate Virtual Environment

Windows

python -m venv venv
venv\Scripts\activate


Mac / Linux

python3 -m venv venv
source venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables

Create .env file in project root:

DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/finance_db

5️⃣ Create PostgreSQL Database

Using pgAdmin or terminal:

CREATE DATABASE finance_db;

6️⃣ Run the Server
uvicorn app.main:app --reload


Server will run at:

http://127.0.0.1:8000

📘 API Documentation

Swagger UI (Auto-generated):

http://127.0.0.1:8000/docs

🧪 API Testing Flow (Recommended Order)
1️⃣ Create Category
POST /categories

2️⃣ Create Budget
POST /budgets

3️⃣ Add Expense
POST /expenses

4️⃣ Budget Monitoring
GET /budgets/status

5️⃣ Monthly Report
GET /reports/monthly?year=YYYY&month=MM

6️⃣ Yearly Report
GET /reports/yearly?year=YYYY

7️⃣ Spending Trend
GET /reports/trend

🔐 Data Integrity & Validation

Unique category names enforced

Foreign key validation for expenses

Clean error handling using HTTP status codes

Strict JSON validation using Pydantic

🧠 Design Decisions

Layered architecture (routers, services, models, schemas)

Service layer for business logic and aggregation

Database constraints for data consistency

Designed to be scalable and production-ready


👤 Author

Priyanshu Kumar Gupta