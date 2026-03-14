#Loprice items
from pydantic import BaseModel, EmailStr
from typing import List


class UserModel(BaseModel):
    user_id: str 
    user_type: str
    email: str
    password: str
    access_level: int # 1=read only, 2=read and write, 3=read, write and update, 4=read,write,update and delete 
    user_token: str | None = None#we keep one month pending token
    image_url: str | None = None
    date_joint: str | None = None
    created_by: str | None = None
    
class EjabberdUserModel(BaseModel):
    username: str 
    type: int
    password: str
    serverkey: str
    iterationcount: int
    created_at: str
    
class UserUpdateIdModel(BaseModel):
    user_id: str
    column: int
    value: str
    
    
class SignUpUserModel(BaseModel):
    user_id: str | None = None
    email: str
    password: str
    user_type: str
    trx_ref: str
    
class PersonalInformationModel(BaseModel):
    personal_info_id: int | None = None

    user_id: str | None = None
  
    first_name: str  | None = None
    second_name: str | None = None
    last_name: str | None = None
    gender: str | None = None
    age: int | None = None
    nationality: str
    national_id: str | None = None
    tin_number: str | None = None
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


class TransactionAccountModel(BaseModel):
    transaction_account_id: str | None = None

    user_id: int | None = None

    account_type: str
    date_opened: str
    active: str | None = None
    split_percentage: int | None = None
    bank_acc_number: str
    bank_acc_name: str
    bank_name: str

class TransactionHistoryModel(BaseModel):
    transaction_history_id: str 

    user_id: str | None = None #Who did the transaction
    residential_id: int | None = None #If transaction is for house advanced payments
    
    amount: int
    transaction_date: str
    transaction_ref: str #flutterwave ref
    transaction_for: str | None = None #This is meant for property manager who listed the house
    transaction_description: str | None = None
    transaction_status: str
    reserved_1: str | None = None
    reserved_2: str | None = None
    
    
class TransactionHistorySearchModel(BaseModel):
    column: int
    value: str

class EmployeeModel(BaseModel):
    employee_id: int | None = None

    user_id: int | None = None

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



class ResidentialModel(BaseModel):
    residential_id: int | None = None

    user_id: str #User or manager of the residential
    
    residential_type: str | None = None #types: room, apartment (rooms,sitting, dinning, kitchen, toilet), house, jitbox
    number_of_rooms: int | None = None
    rent: int 
    advance_payment_months: int
        
    country: str
    region: str 
    district: str 
    
    #Count was meant for Countries using Count instead of district. 
    #Now count carry the data for places for location which comes from street data which are no longer actual streets rather than places
    count: str 
    
    ward: str 
    
    #Street will call the data for actual streets which user input direct from the interface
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

    general_description: str 
    availability_status: str
    
    #This is intended for user who shows interest in renting this residence
    interested_user_of_residence: str | None = None 
    
    cover_url: str 
    thumbnail_url: str | None = None
    
    the_residential_token: str | None = None
    the_residential_qr: str | None = None
    reserved_1: str | None = None #The token
    reserved_2: str | None = None
    
class ResidentialSearchModel2(BaseModel):
    user_id: str 
    column: int
    value: str
    
    
class ResidentialSearchModel(BaseModel):
    column: int
    value: str
    
class ResidentialAvailabilityModel(BaseModel):
    residential_id: int 
    availability_status_flag: str
    interested_user_of_residence: str
    advance_payment_months: int

class ResidentialDeleteModel(BaseModel):
    residential_id: int
    user_id: str



class ServerModel(BaseModel):
    server_id: int | None = None
    
    
    #User who plays admin to the server
    user_id:  str | None = None
    
    #This is intended for user who shows interest in renting this server
    interested_user_of_server: str | None = None
    
    server_type: str | None = None #ice, message,video, mail, api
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




    #Any user who payed advance payment for residential 
    #should be able to register hi/her self as tenant to the property 
    #manager listing the residential upon successful transaction
class TenantModel(BaseModel):
    tenant_id: int | None = None

    user_id: str
    residential_id: int
    payment_option: str | None = None
    subscription_bill: str | None = None
    rent: str
    advance_payments: str | None = None
    tenant_of: str #This is meant for property manager who listed the house
    reserved_1: str | None = None
    reserved_2: str | None = None

class MediaCenterModel(BaseModel):
    media_id: int | None = None

    user_id: str | None = None
    residential_id: int | None = None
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


class MediaCenterSearchModel(BaseModel):
    column: int
    value: str
    
class MediaCenterSearchModel2(BaseModel):
    user_id: str
    column: int
    value: str
    
    
class StreamModel(BaseModel):
    pipeowner: str
    filename: str 
    audioport: int
    videoport: int
    action: str | None = None
    
    
    
    
class EmailSchema(BaseModel):
    email: List[EmailStr]

class Email(BaseModel):
    email: str
    user_id: str
    password: str