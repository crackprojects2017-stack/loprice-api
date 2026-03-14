from sqlmodel import Field, Session, SQLModel, create_engine, select
from dbschema import Employee
from itemsmodel import EmployeeModel
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)




#EmployeeModel table
def create_employee(employee: EmployeeModel):
    employees = Employee(
        user_id = employee.user_id,
        pension_membership_id = employee.pension_membership_id,
        health_mebership_id = employee.health_mebership_id,
        employement_date = employee.employement_date,
        employement_terms = employee.employement_terms,
        job_role_type = employee.job_role_type,
        gross_salary = employee.gross_salary,
        basic_salary = employee.basic_salary,
        payee_10_pcnt = employee.payee_10_pcnt,
        pension = employee.pension,
        health = employee.health,
        takehome = employee.takehome
    )
    with Session(engine) as session:
        results = session.add(employees)
        session.commit()
        session.close()
        return {"message" : "Employee created successfully" }

def select_employee():
    with Session(engine) as session:
        statement = select(Employee)
        results = session.exec(statement)
        return results.all()
 

def select_employee_employee_id(employee_id:int):
    with Session(engine) as session:
        statement = select(Employee).where(Employee.employee_id == employee_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Employee doesn't exist" }
        return results1[0]
        
def select_employee_user_id(user_id:str):
    with Session(engine) as session:
        statement = select(Employee).where(Employee.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Employee doesn't exist" }
        return results1[0]

def update_employee_columns(employee: EmployeeModel):
    with Session(engine) as session:
        statement = select(Employee).where(Employee.user_id == employee.user_id)
        results = session.exec(statement)  
        employees = results.all()
        for employee1 in employees:
           
            employee1.user_id = employee.user_id
            employee1.pension_membership_id = employee.pension_membership_id
            employee1.health_mebership_id = employee.health_mebership_id
            employee1.employement_date = employee.employement_date
            employee1.employement_terms = employee.employement_terms
            employee1.job_role_type = employee.job_role_type
            employee1.gross_salary = employee.gross_salary
            employee1.basic_salary = employee.basic_salary
            employee1.payee_10_pcnt = employee.payee_10_pcnt
            employee1.pension = employee.pension
            employee1.health = employee.health
            employee1.takehome = employee.takehome
            
            results1 = session.add(employee1)
            session.commit()
            session.refresh(employee1)
            return {"message" : "Employee updated successfully" }



def delete_employee(employee_id: int):
    with Session(engine) as session:
        statement = select(Employee).where(Employee.employee_id == employee_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Employee doesn't exist" }
        for employee in results1 :
            results2 = session.delete(employee)
            session.commit()
        return {"message" : "Employee deleted successfully" }
        
        
def delete_employee_user_id(user_id: str):
    with Session(engine) as session:
        statement = select(Employee).where(Employee.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Employee doesn't exist" }
        for employee in results1 :
            results2 = session.delete(employee)
            session.commit()
        return {"message" : "Employee deleted successfully" }