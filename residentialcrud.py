from sqlmodel import Field, Session, SQLModel, create_engine, select
from dbschema import Residential, User
from itemsmodel import ResidentialModel, ResidentialAvailabilityModel, ResidentialSearchModel2
from lopriceauthentication import verify_publickey, create_onpayment_token, create_tenants_token, create_offer_token, check_onpayment_token, check_onpayment_token2, get_remaining_jwt_expiration
from datetime import datetime, timedelta, timezone
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)




#ResidentialModel table
def create_residential(residential: ResidentialModel):
    
    availability = residential.availability_status
    token = None
    
    if (availability == "offer" ) :
       token = create_offer_token(residential.user_id) 
    else :
        token = None
    
    residential = Residential(
        #residential_id = residential.residential_id,

        user_id = residential.user_id,
        
        residential_type = residential.residential_type,
        number_of_rooms = residential.number_of_rooms,
        rent = residential.rent,
        advance_payment_months = residential.advance_payment_months,
        
        country = residential.country,
        region = residential.region,
        district = residential.district,
        count = residential.count,
        ward = residential.ward,
        street = residential.street,
        longitude = residential.longitude,
        latitude = residential.latitude,

        individual_electricity = residential.individual_electricity,
        shared_electricity = residential.shared_electricity,
        has_water_supply = residential.has_water_supply,
        number_of_toilets = residential.number_of_toilets,
        shared_toilets= residential.shared_toilets,
        has_fence = residential.has_fence,
        has_parking = residential.has_parking,
        furnished = residential.furnished,

        general_description = residential.general_description,
        availability_status = residential.availability_status,
        interested_user_of_residence = residential.interested_user_of_residence,
        cover_url = residential.cover_url,
        thumbnail_url = residential.thumbnail_url,
        the_residential_token = token
    )
    with Session(engine) as session:
        results = session.add(residential)
        session.commit()
        session.close()
        return {"message" : "Residential created successfully" }

def select_residential():
    with Session(engine) as session:
        statement = select(Residential)
        results = session.exec(statement)
        return results.all()

def select_residential_user_id(user_id: str):
    with Session(engine) as session:
        statement = select(Residential).where(Residential.user_id == user_id)
        results = session.exec(statement)
        return results.all()
 
        
def select_residential_column_value(column: int, value: str):
    statement = select(Residential)
    with Session(engine) as session:
        if (column == 1 ):
            id = int(value)
            statement = select(Residential).where(Residential.residential_id == id)
        elif (column == 2 ):
            statement = select(Residential).where(Residential.user_id == value)
        elif (column == 3 ):
           statement = select(Residential).where(Residential.residential_type == value)
        elif (column == 4 ):
           rooms = int(value)
           statement = select(Residential).where(Residential.number_of_rooms == rooms)
        elif (column == 5 ):
           rent = int(value)
           statement = select(Residential).where(Residential.rent == rent)
        elif (column == 6 ):
           adv  = int(value)
           statement = select(Residential).where(Residential.advance_payment_months == adv)
        elif (column == 7 ):
           statement = select(Residential).where(Residential.country == value)
        elif (column == 8 ):
           statement = select(Residential).where(Residential.region == value)
        elif (column == 9 ):
           statement = select(Residential).where(Residential.district == value)
        elif (column == 11 ):
           statement = select(Residential).where(Residential.ward == value)
        elif (column == 12 ):
           statement = select(Residential).where(Residential.street == value)
        elif (column == 20 ):
           statement = select(Residential).where(Residential.has_fence == value)
        elif (column == 21 ):
           statement = select(Residential).where(Residential.has_parking == value)
        elif (column == 22 ):
           statement = select(Residential).where(Residential.furnished == value)
        elif (column == 24 ):
           statement = select(Residential).where(Residential.availability_status == value)
        elif (column == 25 ):
           statement = select(Residential).where(Residential.interested_user_of_residence == value)
        elif (column == 251 ):
           statement = select(Residential.residential_id, Residential.interested_user_of_residence).where(Residential.availability_status == value, Residential.interested_user_of_residence != None).distinct()
           results = session.exec(statement).all()
           
           list = []
           for r_id, int_user in results:
               list.append({"residential_id" : r_id, "interested_user_of_residence" : int_user})
           return list
           
        results = session.exec(statement)
        return results.all()
        
def select_residential_manager_column_value(user: str, column: int, value: str):
    statement = select(Residential).where(Residential.user_id == user)
    with Session(engine) as session:
        if (column == 1 ):
            id = int(value)
            statement = select(Residential).where(Residential.user_id == user, Residential.residential_id == id)
        elif (column == 2 ):
            statement = select(Residential).where(Residential.user_id == user, Residential.user_id == value)
        elif (column == 3 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.residential_type == value)
        elif (column == 4 ):
           rooms = int(value)
           statement = select(Residential).where(Residential.user_id == user, Residential.number_of_rooms == rooms)
        elif (column == 5 ):
           rent = int(value)
           statement = select(Residential).where(Residential.user_id == user, Residential.rent == rent)
        elif (column == 6 ):
           adv  = int(value)
           statement = select(Residential).where(Residential.user_id == user, Residential.advance_payment_months == adv)
        elif (column == 7 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.country == value)
        elif (column == 8 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.region == value)
        elif (column == 9 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.district == value)
        elif (column == 11 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.ward == value)
        elif (column == 12 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.street == value)
        elif (column == 20 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.has_fence == value)
        elif (column == 21 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.has_parking == value)
        elif (column == 22 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.furnished == value)
        elif (column == 24 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.availability_status == value)
        elif (column == 25 ):
           statement = select(Residential).where(Residential.user_id == user, Residential.interested_user_of_residence == value)
        elif (column == 251 ):
           statement = select(Residential.residential_id, Residential.interested_user_of_residence).where(Residential.user_id == user, Residential.availability_status == value, Residential.interested_user_of_residence != None).distinct()
           results = session.exec(statement).all()
           
           list = []
           for r_id, int_user in results:
               list.append({"residential_id" : r_id, "interested_user_of_residence" : int_user})
           return list
               
        results = session.exec(statement)
        return results.all()
        
        
        
        
#Tenants after seeing the residential wants to know as many informations as they are available regarding the availability
#of the residential they are interested with. Here we establish rules and information to both users who wants to know 
#and being governed about the residential he/she posses or about to posses and how payments should be in order to
# continue to live within the respective residential.
#We give the property manager the mandate to decide whether to kick the tenant, to give additions days on late payments 
#or any action the manager see fit under this function 
def check_residential_availability_status(residential: ResidentialAvailabilityModel):
    with Session(engine) as session:
        statement = select(Residential).where(Residential.residential_id == residential.residential_id)
        results = session.exec(statement)  
        residentials = results.all()
        
        availability = residentials[0].availability_status
        
        
        #If the status of the residential is (onpayment). the user who put residential on payment state have
        #6 minutes to make payments. If fail to pay within this timeline we expire his payment token and give 
        #chance to other user. He is not allowed to make payment again for that particula residential until
        #other user initiate payments and set it to (onpayment) and his token invalidated
        if (availability == "onpayment"):
            interesteduser = residentials[0].interested_user_of_residence
            residentialmanager = residentials[0].user_id
            if (interesteduser == residential.interested_user_of_residence) :
                if ("successful" == residential.availability_status_flag) :
                    
                    
                    token2 = create_tenants_token(residential.interested_user_of_residence, residential.advance_payment_months)
                    
                    for residential1 in residentials:
                       
                        residential1.residential_id = residential.residential_id

                        residential1.availability_status = "rented"
                        #residential1.interested_user_of_residence = residential.interested_user_of_residence
                        residential1.the_residential_token = token2
                        residential1.advance_payment_months = 1
                        
                        results1 = session.add(residential1)
                        session.commit()
                        session.refresh(residential1)
                        return {"message" : "Leasing proccess completed successfully. Please contact your property manager to take your keys" }
                else :
                    return check_onpayment_token(residentials[0].the_residential_token)
                         
            else :
      
                if check_onpayment_token2(residentials[0].the_residential_token) :
                    remaining_time = get_remaining_jwt_expiration(residentials[0].the_residential_token)
                    return {"message" : f"Someone is making payments for this residential right now. Please wait for {remaining_time} and try again!" }
                
                else :

                    user = residential.interested_user_of_residence
                    token = create_onpayment_token(user)
                    
                    for residential1 in residentials:
                       
                        residential1.residential_id = residential.residential_id

                        residential1.availability_status = "onpayment"
                        residential1.interested_user_of_residence = residential.interested_user_of_residence
                        residential1.the_residential_token = token
                        
                        results1 = session.add(residential1)
                        session.commit()
                        session.refresh(residential1)
                        return {"message" : "Allowed" }
                        
                        
                        
                        
                        
        #If the status of the residential is (onmarket) any user is allowed to make payments instantly
        elif (availability == "onmarket"):
            user = residential.interested_user_of_residence
            token = create_onpayment_token(user)
            
            
            for residential1 in residentials:
               
                residential1.residential_id = residential.residential_id

                residential1.availability_status = "onpayment"
                residential1.interested_user_of_residence = residential.interested_user_of_residence
                residential1.the_residential_token = token
                
                results1 = session.add(residential1)
                session.commit()
                session.refresh(residential1)
                return {"message" : "Allowed" }
                
                
        #If the status of the residential is (offer) any user is allowed to take the offer. However these offer are intended to raise
        #the company revenues by attracting new user. TODO: when user base grew larger it is advised to change this in order to allow 
        #only new users to enter the competition on the offer. These new user should be only the ones registered within the offer token
        elif (availability == "offer"):
            
            
            if check_onpayment_token2(residentials[0].the_residential_token) :
                remaining_time = get_remaining_jwt_expiration(residentials[0].the_residential_token)
                return {"message" : f"This offered residential will be available onmarket in {remaining_time} . Be on alert and be the first to get it when it is ready!" }
                
            else :
            #TODO: Change to allow only attracted new user of the offer.
                user = residential.interested_user_of_residence
                token = create_onpayment_token(user)
                
                
                for residential1 in residentials:
                   
                    residential1.residential_id = residential.residential_id

                    residential1.availability_status = "onpayment"
                    residential1.interested_user_of_residence = residential.interested_user_of_residence
                    residential1.the_residential_token = token
                    
                    results1 = session.add(residential1)
                    session.commit()
                    session.refresh(residential1)
                    return {"message" : "Allowed" }
                    
                    
                    
                    
                    
                    
        ##If the status of the residential is (rented). We etablish several rules. 1. The tenant who rented the residential 
        #have the resiponsibility to make payments of this residential every time his token credit is near to finish or expire. This is to say
        #the tenant will hold this residential as long as his token did not expire. 2. When the token is expired the tenant should seek to the 
        #manager addition time to make payments or the manager is able to change the status of the residential to (onmarket) so that other user can claime it
        elif (availability == "rented"):

            if ("successful" == residential.availability_status_flag) :
                        
                        
                token2 = create_tenants_token(residential.interested_user_of_residence, residential.advance_payment_months)
                remaining_time = get_remaining_jwt_expiration(token2)
                            
                for residential1 in residentials:
                               
                    residential1.residential_id = residential.residential_id

                    residential1.availability_status = "rented"
                    #residential1.interested_user_of_residence = residential.interested_user_of_residence
                    residential1.the_residential_token = token2
                    residential1.advance_payment_months = 1
                                    
                    results1 = session.add(residential1)
                    session.commit()
                    session.refresh(residential1)
                    return {"message" : f"Thank you for your payments. You have succesfully paid rent for another term of {remaining_time}" }
                            
            else :
            
                user = residential.interested_user_of_residence
                interesteduser = residentials[0].interested_user_of_residence
                residentialmanager = residentials[0].user_id
                if ( user == interesteduser ) :
                    if ( user == residentialmanager ) :
                        #leave it for now
                        return {"message" : "Rented" }
                    else :
                        if check_onpayment_token2(residentials[0].the_residential_token) :
                            remaining_time = get_remaining_jwt_expiration(residentials[0].the_residential_token)
                            return {"message" : f"Thank you for being with us. You are our tenant now. Your comming payments is due in {remaining_time}! We are reminding you to make your comming payment on time" }
                            
                        else :
                            return {"message" : f"Your rent is overdue. We are reminding you to make payments for your residential on time. If there is any issue please contact your property manager" }
                            
                        
                else :
                    if ( user == residentialmanager ) :
                        #leave it for now
                        return {"message" : "Rented" }
                    else :
                
                        if check_onpayment_token2(residentials[0].the_residential_token) :
                            remaining_time = get_remaining_jwt_expiration(residentials[0].the_residential_token)
                            return {"message" : f"Thank you for showing interest for this residential. This residential is rented! However our tenant has due date payment in  {remaining_time} . Please contact our property manager to see if the other user has any plans to migrate to other residential" }
                         
                        else :
                            return {"message" : f"Rent payments for this tenant is overdue. If you are interested please contact property manager to see if it is available" }
                            
                        
                        
        else :
            return {"message" : "Not allowed" }
                    
def update_residential_columns(residential: ResidentialModel):
    
    availability = residential.availability_status
    token = None
    
    if (availability == "offer" ) :
       token = create_offer_token(residential.user_id) 
    else :
        token = None
    
    
    with Session(engine) as session:
        statement = select(Residential).where(Residential.residential_id == residential.residential_id)
        results = session.exec(statement)  
        residentials = results.all()
        for residential1 in residentials:
           
            residential1.residential_id = residential.residential_id
            residential1.user_id = residential.user_id
            
            residential1.residential_type = residential.residential_type
            residential1.number_of_rooms = residential.number_of_rooms
            residential1.rent = residential.rent
            residential1.advance_payment_months = residential.advance_payment_months
                
            residential1.country = residential.country
            residential1.region = residential.region
            residential1.district = residential.district
            residential1.count = residential.count
            residential1.ward = residential.ward
            residential1.street = residential.street
            residential1.longitude = residential.longitude
            residential1.latitude = residential.latitude

            residential1.individual_electricity = residential.individual_electricity
            residential1.shared_electricity = residential.shared_electricity
            residential1.has_water_supply = residential.has_water_supply
            residential1.number_of_toilets = residential.number_of_toilets
            residential1.shared_toilets= residential.shared_toilets
            residential1.has_fence = residential.has_fence
            residential1.has_parking = residential.has_parking
            residential1.furnished = residential.furnished

            residential1.general_description = residential.general_description
            residential1.availability_status = residential.availability_status
            residential1.interested_user_of_residence = residential.interested_user_of_residence
            residential1.cover_url = residential.cover_url
            residential1.thumbnail_url = residential.thumbnail_url
            residential1.the_residential_token = token
            
            results1 = session.add(residential1)
            session.commit()
            session.refresh(residential1)
            return {"message" : "House updated successfully" }
            
            
            
def update_residential_manager_columns(residential: ResidentialModel):
    
    availability = residential.availability_status
    token = None
    
    if (availability == "offer" ) :
       token = create_offer_token(residential.user_id) 
    else :
        token = None
    
    with Session(engine) as session:
        statement = select(Residential).where(Residential.residential_id == residential.residential_id)
        results = session.exec(statement)  
        residentials = results.all()
        for residential1 in residentials:
           
            residential1.residential_id = residential.residential_id
            #residential1.user_id = residential.user_id
            
            residential1.residential_type = residential.residential_type
            residential1.number_of_rooms = residential.number_of_rooms
            residential1.rent = residential.rent
            residential1.advance_payment_months = residential.advance_payment_months
                
            residential1.country = residential.country
            residential1.region = residential.region
            residential1.district = residential.district
            residential1.count = residential.count
            residential1.ward = residential.ward
            residential1.street = residential.street
            residential1.longitude = residential.longitude
            residential1.latitude = residential.latitude

            residential1.individual_electricity = residential.individual_electricity
            residential1.shared_electricity = residential.shared_electricity
            residential1.has_water_supply = residential.has_water_supply
            residential1.number_of_toilets = residential.number_of_toilets
            residential1.shared_toilets= residential.shared_toilets
            residential1.has_fence = residential.has_fence
            residential1.has_parking = residential.has_parking
            residential1.furnished = residential.furnished

            residential1.general_description = residential.general_description
            residential1.availability_status = residential.availability_status
            residential1.interested_user_of_residence = residential.interested_user_of_residence
            residential1.cover_url = residential.cover_url
            residential1.thumbnail_url = residential.thumbnail_url
            residential1.the_residential_token = token
            
            results1 = session.add(residential1)
            session.commit()
            session.refresh(residential1)
            return {"message" : "House updated successfully" }            
            
        


def delete_residential(user_id: str, residential_id: int):
    with Session(engine) as session:
        statement = select(Residential).where(Residential.residential_id == residential_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Residential doesn't exist" }
       
        statement = select(User).where(User.user_id == user_id)
        results = session.exec(statement)
        users = results.all()
        
        if len(users) == 1 :
            
            usertype = users[0].user_type
            accesslevel = users[0].access_level
            
            
            if  usertype == "manager" :
                if accesslevel >= 4:
                    for residential in results1 :
                        results2 = session.delete(residential)
                        session.commit()
                    return {"message" : "Residential deleted successfully" }
            elif  usertype == "employee" :
                if accesslevel >= 3:
                    for residential in results1 :
                        results2 = session.delete(residential)
                        session.commit()
                    return {"message" : "Residential deleted successfully" }

                    
            elif  usertype == "admin" :
                if accesslevel >= 2:
                    for residential in results1 :
                        results2 = session.delete(residential)
                        session.commit()
                    return {"message" : "Residential deleted successfully" }

                    
            elif  usertype == "owner" :
                if accesslevel >= 1:
                    for residential in results1 :
                        results2 = session.delete(residential)
                        session.commit()
                    return {"message" : "Residential deleted successfully" }

            else :
                raise {"message" : "Residential doesn't exist2" }
            
                
        return {"message" : "Residential doesn't exist2" }
