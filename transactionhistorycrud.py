from sqlmodel import Field, Session, SQLModel, create_engine, select
from dbschema import TransactionHistory
from itemsmodel import TransactionHistoryModel
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)




#TransactionHistoryModel table
def create_transaction(transaction: TransactionHistoryModel):
    transactions = TransactionHistory(
        transaction_history_id=transaction.transaction_history_id,
        user_id = transaction.user_id,
        residential_id = transaction.residential_id,
        amount = transaction.amount,
        transaction_date = transaction.transaction_date,
        transaction_ref = transaction.transaction_ref,
        transaction_for = transaction.transaction_for,
        transaction_status = transaction.transaction_status
    )
    with Session(engine) as session:
        results = session.add(transactions)
        session.commit()
        session.close()
        return {"message" : "TransactionHistory created successfully" }

def select_transaction():
    with Session(engine) as session:
        statement = select(TransactionHistory)
        results = session.exec(statement)
        return results.all()

def select_transaction_user_id(user_id:str):
    with Session(engine) as session:
        statement = select(TransactionHistory).where(TransactionHistory.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "TransactionHistory doesn't exist" }
        return results1[0]
        
def select_transaction_column_value(column: int, value: str):
    statement = select(TransactionHistory)
    with Session(engine) as session:
        if (column == 1 ):
            statement = select(TransactionHistory).where(TransactionHistory.transaction_history_id == value)
        elif (column == 2 ):
           statement = select(TransactionHistory).where(TransactionHistory.user_id == value)
        elif (column == 3 ):
           statement = select(TransactionHistory).where(TransactionHistory.amount == value)
        elif (column == 4 ):
           statement = select(TransactionHistory).where(TransactionHistory.transaction_date == value)
        elif (column == 5 ):
           statement = select(TransactionHistory).where(TransactionHistory.transaction_ref == value)
        elif (column == 6 ):
           statement = select(TransactionHistory).where(TransactionHistory.transaction_for == value)
        elif (column == 7 ):
           statement = select(TransactionHistory).where(TransactionHistory.transaction_description == value)
        elif (column == 8 ):
           statement = select(TransactionHistory).where(TransactionHistory.transaction_status == value)
  
         
        results = session.exec(statement)
        return results.all()
        
        

def delete_transaction(user_id: str):
    with Session(engine) as session:
        statement = select(TransactionHistory).where(TransactionHistory.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "TransactionHistory doesn't exist" }
        for transaction in results1 :
            results2 = session.delete(transaction)
            session.commit()
        return {"message" : "TransactionHistory deleted successfully" }
