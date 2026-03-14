from sqlmodel import Field, Session, SQLModel, create_engine, select
from usercrud import User
from dbschema import SignUpUser
import time
from datetime import datetime, timedelta, timezone
from typing import Annotated
import random
import string

import jwt
from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jwt.exceptions import InvalidTokenError
from passlib.context import CryptContext
from pydantic import BaseModel

# to get a string like this run:
# openssl rand -hex 32
SECRET_KEY = "d50c6a9395b320e7007fdabc97ee2c4d0de56950ca13ec3f4771772d1dbc6b6"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 365 * 30 # Thirt years
SIGN_UP_TOKEN_EXPIRE_MINUTES = 60 * 24# Twenty four hours
ONPAYMENT_TOKEN_EXPIRE_MINUTES = 6# Six minutes
OFFER_TOKEN_EXPIRE_MINUTES = 60 * 24 * 10# Ten days
TENANT_TOKEN_EXPIRE_MINUTES = 60 * 24 * 31# One month
LOPRICE_API_PRODUCTION_ENV_PUBLIC_KEY = "FLWPUBK-5171e2160a027de04132fb8bae05ec41-X";
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)





class Token(BaseModel):
    user_id: str 
    email: str
    image_url: str | None = None
    
    user_type: str
    user_token: str
    token_type: str
    access_level: int # 1=read only, 2=read and write, 3=read, write and update, 4=read,write,update and delete 




pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")




def get_random_string(length: int):
    random_string = ''.join(random.choices(string.ascii_letters + string.digits, k=length))
    return random_string


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    return pwd_context.hash(password)

def verify_publickey(pbk: str):
    if pbk == LOPRICE_API_PRODUCTION_ENV_PUBLIC_KEY :
        return True
    return False
    
def verify_publickey2(token: Annotated[str, Depends(oauth2_scheme)]):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if token != LOPRICE_API_PRODUCTION_ENV_PUBLIC_KEY :
        return credentials_exception
    
    
def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
    
    #One moth waiting period before the tenant or user gets company preveledged services
def create_citizen_one_month_waiting_token(user: str):
    access_token_expires = timedelta(minutes=TENANT_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"user_id": user}, expires_delta=access_token_expires) 
    return access_token
    
    
def create_onpayment_token(user: str):
    access_token_expires = timedelta(minutes=ONPAYMENT_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"user_id": user}, expires_delta=access_token_expires) 
    return access_token
    
def create_password_reset_token(user: str):
    access_token_expires = timedelta(minutes=ONPAYMENT_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"user_id": user}, expires_delta=access_token_expires) 
    return access_token
    

def create_tenants_token(user: str, advance_payment_months: int):
    access_token_expires = timedelta(minutes=TENANT_TOKEN_EXPIRE_MINUTES * advance_payment_months)
    access_token = create_access_token(data={"user_id": user}, expires_delta=access_token_expires) 
    return access_token
    
    
def create_offer_token(user: str):
    access_token_expires = timedelta(minutes=OFFER_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(data={"user_id": user}, expires_delta=access_token_expires) 
    return access_token
    
def check_onpayment_token(token: Annotated[str, Depends(oauth2_scheme)]):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        if username is None:
            return {"message" : "Null user" }
        else : 
            return {"message" : "Allowed" }
    except InvalidTokenError:
        return {"message" : "Your payment token for this residential is expired!" }
    
def check_onpayment_token2(token: Annotated[str, Depends(oauth2_scheme)]):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        if username is None:
            return True
        else : 
            return True
    except InvalidTokenError:
        return False
        
        
        
def get_remaining_jwt_expiration(token: Annotated[str, Depends(oauth2_scheme)]):
        """
        Calculates the remaining expiration time of a JWT token.

        Args:
            token (str): The JWT token string.
            secret_key (str): The secret key used to sign the JWT.
            algorithms (list): A list of allowed algorithms for decoding.

        Returns:
            timedelta or None: The remaining time until expiration as a timedelta object,
                               or None if the token is already expired or invalid.
        """
        try:
            payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            expiration_timestamp = payload.get("exp")

            if expiration_timestamp is None:
                return None  # No expiration time in the token

            expiration_datetime = datetime.fromtimestamp(expiration_timestamp)
            current_datetime = datetime.now()

            if expiration_datetime > current_datetime:
                remaining_time = expiration_datetime - current_datetime
                return remaining_time
            else:
                return timedelta(seconds=0)  # Token is expired
        except jwt.ExpiredSignatureError:
            return timedelta(seconds=0)  # Token is expired
        except jwt.InvalidTokenError:
            return None  # Invalid token



async def verify_citizen(token: Annotated[str, Depends(oauth2_scheme)]):
    
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Request access permission to make this operation",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2_2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User banned from using services",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception3 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sorry! You are not authorized to make any operation to Loprice platform",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        usertype = payload.get("user_type")
        accesslevel = payload.get("access_level")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    with Session(engine) as session:
        statement = select(User).where(User.user_id == username)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
           
            if  usertype == "outcast":
                raise credentials_exception3
                
            elif  usertype == "banned" :
                raise credentials_exception2_2
                
            elif  usertype == "citizen" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "tenant" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "manager" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            
            elif  usertype == "employee" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "admin" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "owner" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            else :
                raise credentials_exception2_2
        
            
        return credentials_exception3



async def verify_manager(token: Annotated[str, Depends(oauth2_scheme)]):
    
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Request access permission to make this operation",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2_2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User banned from using services",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception3 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sorry! You are not authorized to make any operation to Loprice platform",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        usertype = payload.get("user_type")
        accesslevel = payload.get("access_level")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    with Session(engine) as session:
        statement = select(User).where(User.user_id == username)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
            
            if  usertype == "manager" :
                if accesslevel >= 3:
                    return users[0]
                raise credentials_exception2
            
            elif  usertype == "employee" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "admin" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "owner" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            else :
                raise credentials_exception2_2
        
            
        return credentials_exception3




async def verify_manager2(token: Annotated[str, Depends(oauth2_scheme)]):
    
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Request access permission to make this operation",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2_2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User banned from using services",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception3 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sorry! You are not authorized to make any operation to Loprice platform",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        usertype = payload.get("user_type")
        accesslevel = payload.get("access_level")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    with Session(engine) as session:
        statement = select(User).where(User.user_id == username)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
            
            if  usertype == "manager" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            
            elif  usertype == "employee" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "admin" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "owner" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            else :
                raise credentials_exception2_2
        
            
        return credentials_exception3




async def verify_employee(token: Annotated[str, Depends(oauth2_scheme)]):
    
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Request access permission to make this operation",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2_2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User banned from using services",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception3 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sorry! You are not authorized to make any operation to Loprice platform",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        usertype = payload.get("user_type")
        accesslevel = payload.get("access_level")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    with Session(engine) as session:
        statement = select(User).where(User.user_id == username)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
           
            if  usertype == "employee" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "admin" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "owner" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            else :
                raise credentials_exception2_2
        
            
        return credentials_exception3




async def verify_admin(token: Annotated[str, Depends(oauth2_scheme)]):
    
    
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Request access permission to make this operation",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2_2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User banned from using services",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception3 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sorry! You are not authorized to make any operation to Loprice platform",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        usertype = payload.get("user_type")
        accesslevel = payload.get("access_level")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    with Session(engine) as session:
        statement = select(User).where(User.user_id == username)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
           
            if  usertype == "admin" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
                
            elif  usertype == "owner" :
                if accesslevel >= 1:
                    return users[0]
                raise credentials_exception2
            else :
                raise credentials_exception2_2
        
            
        return credentials_exception3







async def verify_owner(token: Annotated[str, Depends(oauth2_scheme)]):
    
   
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Request access permission to make this operation",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception2_2 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="User banned from using services",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    credentials_exception3 = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Sorry! You are not authorized to make any operation to Loprice platform",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("user_id")
        usertype = payload.get("user_type")
        accesslevel = payload.get("access_level")
        if username is None:
            raise credentials_exception
    except InvalidTokenError:
        raise credentials_exception
    with Session(engine) as session:
        statement = select(User).where(User.user_id == username)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
           
            if  usertype == "owner" :
                return users[0]
            else :
                raise credentials_exception2_2
        
            
        return credentials_exception3







def login_by_user_jid(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):

    with Session(engine) as session:
        statement = select(User).where(User.user_id == form_data.username)
        results = session.exec(statement)
        users = results.all()
        if len(users) == 0 :
            return {"message" : "User doesn't exist" }
        else :
        #    statement = select(SignUpUser).where(SignUpUser.user_id == form_data.username)
        #    results = session.exec(statement)
        #    results2 = results.all()
        #    if len(results2) == 0 :
        #        return {"message" : "User doesn't exist" }
        #    user2 = results2[0]
        #    access_token_expires2 = timedelta(minutes=SIGN_UP_TOKEN_EXPIRE_MINUTES)
        #    access_token2 = create_access_token(
        #        data={"user_id": user2.user_id, "user_type": user2.user_type, "access_level": user2.access_level}, expires_delta=access_token_expires2
        #    ) 
        #    return Token(   user_id=user2.user_id, 
        #                    email=user2.email,
        #                    image_url=user2.image_url,
        #                    user_type=user2.user_type,
        #                    user_token=access_token2,
        #                    token_type="bearer",
        #                    access_level=user2.access_level                                          
        #                )
            user = users[0]
        
            if not verify_password(form_data.password, user.password) :
                raise HTTPException(status_code=400, detail="Incorrect password")

            access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
            access_token = create_access_token(
                data={"user_id": user.user_id, "user_type": user.user_type, "access_level": user.access_level}, expires_delta=access_token_expires
            )
    #       if user is not None :
    #           update_user_jid(user.user_id, 10, access_token)
    #           update_user_jid(user.user_id, 11, access_token_expires)
            
            return Token(   user_id=user.user_id,
                            email=user.email,
                            image_url=user.image_url,
                            user_type=user.user_type,
                            user_token=access_token,
                            token_type="bearer",
                            access_level=user.access_level                                          
                        )
                        
                        
                        
                        
                        
                        
                        

def login_by_user_jid2(user_id: str, password: str):

    with Session(engine) as session:
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)
        users = results.all()
        if len(users) == 0 :
            return False
 
        user = users[0]
        
        if not (password == user.password) :
                return False

        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"user_id": user.user_id, "user_type": user.user_type, "access_level": user.access_level}, expires_delta=access_token_expires
        )

        return access_token

def create_sign_up_user(user_id: str, email: str, password: str, user_type: str, trx_ref: str):
    user = SignUpUser(user_id=user_id, email=email, password=password, user_type=user_type, trx_ref=trx_ref,)
    with Session(engine) as session:
        results = session.add(user)
        session.commit()
        session.close()
        return {"message" : "Sign up user created successfully" }


def create_tmp_user(user_id: str, email: str, password: str, user_type: str, trx_ref: str):
    results = create_sign_up_user(user_id, email, password, user_type, trx_ref)
    return results

    
def select_tmp_user():
    with Session(engine) as session:
        statement = select(SignUpUser)
        results = session.exec(statement)
        return results.all()
        
        
        
def delete_tmp_user(user_id: int):
    with Session(engine) as session:
        statement = select(SignUpUser).where(SignUpUser.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Tmp user doesn't exist" }
        for tmpuser in results1 :
            results2 = session.delete(tmpuser)
            session.commit()
        return {"message" : "Tmp user deleted successfully" }
