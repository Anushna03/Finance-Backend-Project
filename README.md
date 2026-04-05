# Finance Tracking System Backend

This is a FastAPI-based financial record management system built with SQLAlchemy and SQLite.

## Features
* **User Registration:** Supports roles like Admin, Analyst, and Viewer.
* **Transaction Management:** Create, Read, Update, and Delete income/expense records.
* **Financial Summary:** Get total income, total expenses, and current balance.

## Setup Instructions
1. Install dependencies:
   `pip install fastapi uvicorn sqlalchemy passlib[bcrypt]`
2. Run the server:
   `uvicorn main:app --reload`
3. Access API Documentation:
   Go to `http://127.0.0.1:8000/docs` in your browser.