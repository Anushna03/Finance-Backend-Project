from sqlalchemy.orm import Session
from app import models

def create_user(db: Session, user):
    db_user = models.User(
        username=user.username,
        password=user.password,
        role=user.role
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def create_transaction(db: Session, transaction, user_id):
    db_txn = models.Transaction(
        amount=transaction.amount,
        type=transaction.type,
        category=transaction.category,
        date=transaction.date,
        notes=transaction.notes,
        user_id=user_id
    )
    db.add(db_txn)
    db.commit()
    db.refresh(db_txn)
    return db_txn


def get_transactions(db: Session):
    return db.query(models.Transaction).all()


def update_transaction(db: Session, txn_id, data):
    txn = db.query(models.Transaction).filter(models.Transaction.id == txn_id).first()
    if txn:
        txn.amount = data.amount
        txn.type = data.type
        txn.category = data.category
        txn.date = data.date
        txn.notes = data.notes
        db.commit()
    return txn


def delete_transaction(db: Session, txn_id):
    txn = db.query(models.Transaction).filter(models.Transaction.id == txn_id).first()
    if txn:
        db.delete(txn)
        db.commit()
    return txn