from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app import models, schemas, crud
from app.database import SessionLocal, engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# USER REGISTER
@app.post("/register")
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)


# CREATE TRANSACTION
@app.post("/transactions")
def create_transaction(transaction: schemas.TransactionCreate, db: Session = Depends(get_db)):
    return crud.create_transaction(db, transaction, user_id=1)


# GET ALL TRANSACTIONS
@app.get("/transactions")
def get_transactions(db: Session = Depends(get_db)):
    return crud.get_transactions(db)


# UPDATE TRANSACTION
@app.put("/transactions/{txn_id}")
def update_transaction(txn_id: int, data: schemas.TransactionCreate, db: Session = Depends(get_db)):
    txn = crud.update_transaction(db, txn_id, data)
    if not txn:
        raise HTTPException(status_code=404, detail="Not found")
    return txn


# DELETE TRANSACTION
@app.delete("/transactions/{txn_id}")
def delete_transaction(txn_id: int, db: Session = Depends(get_db)):
    txn = crud.delete_transaction(db, txn_id)
    if not txn:
        raise HTTPException(status_code=404, detail="Not found")
    return {"message": "Deleted"}


# SUMMARY
@app.get("/summary")
def summary(db: Session = Depends(get_db)):
    txns = crud.get_transactions(db)
    income = sum(t.amount for t in txns if t.type == "income")
    expense = sum(t.amount for t in txns if t.type == "expense")
    return {
        "total_income": income,
        "total_expense": expense,
        "balance": income - expense
    }