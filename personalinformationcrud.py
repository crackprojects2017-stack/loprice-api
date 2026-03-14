from sqlmodel import Field, Session, SQLModel, create_engine, select
from dbschema import PersonalInformation
from itemsmodel import PersonalInformationModel
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)



#PersonalInformation table
def create_personal_info(info: PersonalInformationModel):
    infos = PersonalInformation(
            user_id = info.user_id,
            first_name = info.first_name,
            second_name = info.second_name,
            last_name = info.last_name,
            gender = info.gender,
            age = info.age,
            nationality = info.nationality,
            national_id = info.national_id,
            tin_number = info.tin_number,
            phone_number = info.phone_number,
            religion = info.religion,
            has_family = info.has_family,
            family_member = info.family_member,
            earning = info.earning,
            
            country = info.country,
            region = info.region,
            district = info.district,
            count = info.count,
            ward = info.ward,
            street = info.street,
    )
    with Session(engine) as session:
        results = session.add(infos)
        session.commit()
        session.close()
        return {"message" : "PersonalInformation created successfully" }
 
def select_personal_info():
    with Session(engine) as session:
        statement = select(PersonalInformation)
        results = session.exec(statement)
        return results.all()

def select_personal_info_user_id(user_id:str):
    with Session(engine) as session:
        statement = select(PersonalInformation).where(PersonalInformation.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "PersonalInformation doesn't exist" }
        return results1[0]

def update_personal_info(info1: PersonalInformationModel):
    with Session(engine) as session:
        statement = select(PersonalInformation).where(PersonalInformation.user_id == info1.user_id)
        results = session.exec(statement)  
        infos = results.all()
        for info in infos:
           
            #personal_info_id = infos.personal_info_id,
            info.user_id = info1.user_id
            info.first_name = info1.first_name
            info.second_name = info1.second_name
            info.last_name = info1.last_name
            info.gender = info1.gender
            info.age = info1.age
            info.nationality = info1.nationality
            info.national_id = info1.national_id
            info.tin_number = info1.tin_number
            info.phone_number = info1.phone_number
            info.religion = info1.religion
            info.has_family = info1.has_family
            info.family_member = info1.family_member
            info.earning = info1.earning
            info.country = info1.country
            info.region = info1.region
            info.district = info1.district
            info.count = info1.count
            info.ward = info1.ward
            info.street = info1.street
            
            results1 = session.add(info)
            session.commit()
            session.refresh(info)
        return {"message" : "PersonalInformation updated successfully" }

def update_personal_info_user_id(user_id: str, column: str, valuetoupdate: str):
    with Session(engine) as session:
        statement = select(PersonalInformation).where(PersonalInformation.user_id == user_id)
        results = session.exec(statement)  
        info = results.one()
        
        if (column == "3" ):
            info.first_name = valuetoupdate
        elif (column == "4" ):
            info.second_name = valuetoupdate
        elif (column == "5" ):
            info.last_name = valuetoupdate
        elif (column == "6" ):
            info.gender = valuetoupdate
        elif (column == "7" ):
            info.age = valuetoupdate
        elif (column == "8" ):
            info.nationality = valuetoupdate
        elif (column == "9" ):
            info.national_id = valuetoupdate
        elif (column == "10" ):
            info.tin_number = valuetoupdate
        elif (column == "11" ):
            info.phone_number = valuetoupdate
        elif (column == "12" ):
            info.religion = valuetoupdate
        elif (column == "13" ):
            info.has_family = valuetoupdate
        elif (column == "14" ):
            info.family_member = valuetoupdate
        elif (column == "15" ):
            info.earning = valuetoupdate
        elif (column == "16" ):
            info.country = valuetoupdate
        elif (column == "17" ):
            info.region = valuetoupdate
        elif (column == "18" ):
            info.district = valuetoupdate
        elif (column == "19" ):
            info.count = valuetoupdate
        elif (column == "20" ):
            info.ward = valuetoupdate
        elif (column == "21" ):
            info.street = valuetoupdate

        results1 = session.add(info)
        session.commit()
        session.refresh(info)
        return {"message" : "PersonalInformation updated successfully" }

def delete_personal_info(user_id: str):
    with Session(engine) as session:
        statement = select(PersonalInformation).where(PersonalInformation.user_id == user_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "PersonalInformation doesn't exist" }
        for info in results1 :
            results2 = session.delete(info)
            session.commit()
        return {"message" : "PersonalInformation deleted successfully" }
