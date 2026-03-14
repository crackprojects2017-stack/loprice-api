#Loprice database Python schema using SQLMODEL library (SQLALCHEMY AND ORM)
from sqlmodel import Field, Session, SQLModel, create_engine, select, Column, TEXT
from passlib.context import CryptContext
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv() 

class User(SQLModel, table=True):
    user_id: str | None = Field(default=None, primary_key=True)
    user_type: str  #type=outcast banned citizen tenant manager employee admin owner
    email: str = Field(index=True)
    password: str
    access_level: int # 1=read only, 2=read and write, 3=read, write and update, 4=read,write,update and delete 
    user_token: str | None = None #we keep one month pending token
    image_url: str | None = None
    date_joint: str | None = None
    created_by: str | None = None
    
class EjabberdUser(SQLModel):
    username: str | None = Field(sa_type=BigInteger, default=None, primary_key=True)
    type: int
    password: str
    serverkey: str
    iterationcount: int
    created_at: str

class SignUpUser(SQLModel, table=True):
    user_id: str | None = Field(sa_type=BigInteger, default=None, primary_key=True)
    email: str
    password: str  
    user_type: str
    trx_ref: str

class PersonalInformation(SQLModel, table=True):
    personal_info_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)
    
    user_id: str | None = Field(default=None, foreign_key="user.user_id")
    
    first_name: str  | None = None
    second_name: str | None = None
    last_name: str | None = None
    gender: str | None = None
    age: int | None = None
    nationality: str
    national_id: str | None = Field(default=None, index=True)
    tin_number: str | None = Field(default=None, index=True)
    phone_number: str | None = None
    religion: str | None = None
    has_family: str | None = None
    family_member: int | None = None
    earning: str | None = None
    country: str | None = None
    region: str | None = None
    district: str | None = None
    count: str | None = None
    ward: str | None = None
    street: str | None = None

class TransactionAccount(SQLModel, table=True):
    transaction_account_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)

    user_id: str | None = Field(default=None, foreign_key="user.user_id")

    account_type: str
    date_opened: str
    status: str | None = None
    split_percentage: int | None = None
    bank_acc_number: str
    bank_acc_name: str
    bank_name: str
    reserved_1: str | None = None
    reserved_2: str | None = None

class TransactionHistory(SQLModel, table=True):
    transaction_history_id: str | None = Field(sa_type=BigInteger, default=None, primary_key=True) #Loprice reference  (tx_ref)
    
    user_id: str | None = Field(default=None, foreign_key="user.user_id") #Who did the transaction
    residential_id: int | None = Field(sa_type=BigInteger, default=None, foreign_key="residential.residential_id") #If transaction is for house advanced payments
    
    amount: int
    transaction_date: str
    transaction_ref: str #flutterwave ref
    transaction_for: str | None = Field(default=None, index=True) #This is meant for property manager who listed the house
    transaction_description: str | None = None
    transaction_status: str
    reserved_1: str | None = None
    reserved_2: str | None = None

#Emloyee is able to do high level operation on database in addition to access level
class Employee(SQLModel, table=True):
    employee_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)

    user_id: str | None = Field(default=None, foreign_key="user.user_id")

    pension_membership_id: str  | None = None
    health_mebership_id: str | None = None
    employement_date: str
    employement_terms: str
    job_role_type: str
    gross_salary: int
    basic_salary: int
    payee_10_pcnt: int
    pension: int
    health: int
    take_home: int
    reserved_1: str | None = None
    reserved_2: str | None = None

class Residential(SQLModel, table=True):
    residential_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)

    user_id: str | None = Field(default=None, foreign_key="user.user_id")
    
    residential_type: str | None = None
    residential_name: str
    number_of_rooms: int | None = None
    rent: int 
    advance_payment_months: int
    service_commission_payments: int #
    country: str
    region: str 
    district: str 
    count: str 
    ward: str 
    street: str | None = None
    longitude: str | None = None
    latitude: str | None = None

    individual_electricity: str | None = None
    shared_electricity: str | None = None
    has_water_supply: str | None = None
    number_of_toilets: int | None = None
    shared_toilets: int | None = None
    has_fence: str | None = None
    has_parking: str | None = None
    furnished: str | None = None

    general_description: str = Field(sa_column=Column(TEXT))
    availability_status: str
    interested_user_of_residence: str | None = Field(default=None, index=True) #This is intended for user who shows interest in renting this residence
    cover_url: str 
    thumbnail_url: str | None = None
    the_residential_token: str | None = None
    the_residential_qr: str | None = None
    reserved_1: str | None = None
    reserved_2: str | None = None
    
    
    
class Server(SQLModel, table=True):
    server_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)
    
    user_id: str | None = Field(default=None, foreign_key="user.user_id")
    
    #Customer of the server
    interested_user_of_server: str | None = Field(default=None, index=True)
    
    server_type: str | None = None #ice, message, video, mail
    vps_name: str | None = None
    cpu: str 
    ram: str 
    hdd: str
    transfer: str | None = None
    subdomain: str | None = None
    api: str | None = None
    port: int | None = None


	#message server
    accountcapacity: str | None = None
    messagecapacity: str | None = None
    callcapacity: str | None = None
  

       

	#video server
    confcapacity: str | None = None
    strmcapacity: str | None = None
    callcapacity: str | None = None

 
    costtype: str | None = None #free, open, leased
    cost: int 
    serverdescription: str | None = None
    
    reserved_1: str | None = None
    reserved_2: str | None = None
    

    

class Tenant(SQLModel, table=True):
    tenant_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)

    user_id: str | None = Field(default=None, foreign_key="user.user_id")
    residential_id: int | None = Field(sa_type=BigInteger, default=None, foreign_key="residential.residential_id")
    payment_option: str | None = None
    subscription_bill: str | None = None
    rent: str
    advance_payments: str | None = None
    tenant_of: str #This is meant for property manager who listed the house
    reserved_1: str | None = None
    reserved_2: str | None = None

class MediaCenter(SQLModel, table=True):
    media_id: int | None = Field(sa_type=BigInteger, default=None, primary_key=True)

    user_id: str | None = Field(default=None, foreign_key="user.user_id")
    residential_id: int | None = Field(sa_type=BigInteger, default=None, foreign_key="residential.residential_id")
g
    media_type: str
    file_title: str
    file_name: str
    file_descriptions: str | None = None
    file_extension: str
    file_quality: str | None = None
    file_url: str
    thumbnail_url: str | None = None
    audioport: int | None = None
    videoport: int | None = None
    reserved_1: str | None = None
    reserved_2: str | None = None


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)


SQLModel.metadata.create_all(engine)

def get_password_hash(password):
    return pwd_context.hash(password)

#user = User(user_id="loprice@loprice.co.tz", user_type="owner", email="loprice@loprice.co.tz", password=get_password_hash("loprice"), access_level= 6)
#with Session(engine) as session:
#    results = session.add(user)
#    session.commit()
#    session.close()

#with Session(engine) as session:
#    statement = select(SignUpUser)#.where(SignUpUser.user_id == " ")
#    results = session.exec(statement)
#    results1 = results.all()
#    if len(results1) == 0 :
#        print("User doesn't exist") 
#    for user in results1 :
#        results2 = session.delete(user)
#        session.commit()
        #print(user)

engine.dispose()