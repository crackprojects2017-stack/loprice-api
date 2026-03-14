from sqlmodel import Field, Session, SQLModel, create_engine, select
from dbschema import User, EjabberdUser
from itemsmodel import UserModel, EjabberdUserModel
from lopriceauthentication import get_password_hash, create_citizen_one_month_waiting_token
from datetime import datetime, timedelta, timezone
from usercrudapilink import create_user3_linker3, create_user3_linker2
from emailserviceapilink import send_signup_mail_linker
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")
database_url2 = os.getenv("DATABASE_URL2")

engine = create_engine(database_url, pool_pre_ping=True)
#engine2 = create_engine(database_url2, pool_pre_ping=True)


#This function should be used with admin users only
def create_user(user: UserModel):
    datejoined = datetime.now(timezone.utc)
    token = create_citizen_one_month_waiting_token(user.user_id)
    
    
    user1 = User(
    user_id=user.user_id, 
    user_type=user.user_type, 
    email=user.email, 
    password=get_password_hash(user.password), 
    access_level=user.access_level, 
    date_joint=f"{datejoined}", 
    created_by=user.created_by,
    user_token=token
    )
    
    #user2 = EjabberdUser(
    #username=user.user_id ,
    #type=0,
    #password=get_password_hash(user.password),
    #serverkey='',
    #iterationcount=0,
    #created_at=f"{datejoined}",
    #)
    
    with Session(engine) as session:
        #Check first if we have this user in this database
        statement = select(User).where(User.user_id == user.user_id)
        results = session.exec(statement)
        wehaveuser = results.all()
        if len(wehaveuser) == 1 :
            return {"message" : "User exist" }
                
                
        #User is absent. Create user
        results1 = session.add(user1)
        session.commit()
        session.close()
        
        #with Session(engine2) as session:

            #Create user in ejabberd
        #    results1 = session.add(user2)
        #    session.commit()
        #    session.close()

        return {"message" : "User created successfully" }

#This was intended to be used by managers with pleviledge to create users only. 
#For some reasone this user may aquire this priviledg when approved in order to sell accounts on behalf of the company
def create_user2(user: UserModel):
    datejoined = datetime.now(timezone.utc)
    token = create_citizen_one_month_waiting_token(user.user_id)
    
    user1 = User(
    user_id=user.user_id, 
    user_type=user.user_type, 
    email=user.email, 
    password=get_password_hash(user.password), 
    access_level=user.access_level, 
    date_joint=f"{datejoined}", 
    created_by=user.created_by,
    user_token=token
    )
    
    with Session(engine) as session:
        #Check first if we have this user in this database
        statement = select(User).where(User.user_id == user.user_id)
        results = session.exec(statement)
        wehaveuser = results.all()
        if len(wehaveuser) == 1 :
            return {"message" : "User exist" }
                
                
        #User is absent. Create user
        results1 = session.add(user1)
        session.commit()
        session.close()

        return {"message" : "User created successfully" }

def select_user():
    with Session(engine) as session:
        statement = select(User)
        results = session.exec(statement)
        return results.all()

def select_user_user_id(user_id: str):
    with Session(engine) as session:
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "User doesn't exist" }
        return results1
        
def validate_user_user_id(user_id: str):
    with Session(engine) as session:
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        return results1

def select_user_column_value(column: int, value: str):
    statement = select(User)
    with Session(engine) as session:
        if (column == 1 ):
            statement = select(User).where(User.user_id == value)
        elif (column == 2 ):
            statement = select(User).where(User.user_type == value)
        elif (column == 3 ):
           statement = select(User).where(User.email == value)
        elif (column == 4 ):
           rooms = int(value)
           statement = select(User).where(User.password == rooms)
        elif (column == 5 ):
           rent = int(value)
           statement = select(User).where(User.access_level == rent)
        elif (column == 6 ):
           adv  = int(value)
           statement = select(User).where(User.logged_in == adv)
        elif (column == 7 ):
           statement = select(User).where(User.token_facebook == value)
        elif (column == 8 ):
           statement = select(User).where(User.token_facebook == value)
        elif (column == 9 ):
           statement = select(User).where(User.token_google == value)
        elif (column == 11 ):
           statement = select(User).where(User.user_token == value)
        elif (column == 12 ):
           statement = select(User).where(User.image_url == value)
 
        results = session.exec(statement)
        return results.all()

def admin_update_user(user: UserModel):
    with Session(engine) as session:
        statement = select(User).where(User.user_id == user.user_id)
        results = session.exec(statement)  
        users = results.all()
        for user1 in users:
               
            user1.user_type = user.user_type      
            user1.email = user.email     
            #user1.password = get_password_hash(user.password)  
            user1.access_level = user.access_level
            user1.logged_in = user.logged_in 
            user1.token_facebook = user.token_facebook 
            user1.token_twitter = user.token_twitter
            user1.token_google = user.token_google 
            user1.user_token = user.user_token
            user1.image_url = user.image_url

            results2 = session.add(user1)
            session.commit()
            session.refresh(user1)
            return {"message" : "User updated successfully" }
        
def update_user_user_id(user_id: str, column: int, value: str):
    with Session(engine) as session:
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)  
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "User not found" }
        user = results1[0]
        
        if (column == 2 ):
            user.user_type = value
        elif (column == 3 ):
            user.email = value
        elif (column == 4 ):
            user.password = get_password_hash(value)
        elif (column == 5 ):
            user.access_level = value
        elif (column == 6 ):
            user.logged_in = value
        elif (column == 7 ):
            user.token_facebook = value
        elif (column == 8 ):
            user.token_twitter = value
        elif (column == 9  ):
            user.token_google = value
        elif (column == 10 ):
            user.user_token = value
        elif (column ==  11 ):
            user.image_url = value

        results2 = session.add(user)
        session.commit()
        session.refresh(user)
        return {"message" : "User updated successfully" }
        
def reset_user_user_id(user_id: str, password: str):
    with Session(engine) as session:
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)  
        users = results.all()
        if len(users) == 0 :
            return False
        for user in users:
            user.password = get_password_hash(password)

        results2 = session.add(user)
        session.commit()
        session.refresh(user)
        return True
        
def delete_user(user_id: str):
    with Session(engine) as session:
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "User doesn't exist" }
        for user in results1 :
            results2 = session.delete(user)
            session.commit()
        return {"message" : "User deleted successfully" }
        

