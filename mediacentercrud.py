from sqlmodel import Field, Session, SQLModel, create_engine, select
from dbschema import MediaCenter
from itemsmodel import MediaCenterModel
import mysql.connector
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

#sqlite_file_name = "database.db"
#sqlite_url = f"sqlite:///{sqlite_file_name}"

#engine = create_engine(sqlite_url, echo=True)

database_url = os.getenv("DATABASE_URL")

engine = create_engine(database_url, pool_pre_ping=True)






#MediaCenter table
def create_media(media: MediaCenterModel): 
    medias = MediaCenter(
    
        user_id = media.user_id,
        residential_id = media.residential_id,
        media_type = media.media_type,
        file_title = media.file_title,
        file_name = media.file_name,
        file_descriptions = media.file_descriptions,
        file_extension = media.file_extension,
        file_quality = media.file_quality,
        file_url = media.file_url,
        thumbnail_url = media.thumbnail_url,
        audioport = media.audioport,
        videoport = media.videoport,
        reserved_1 = media.reserved_1,
        recerved_2 = media.reserved_2
        
    )
    with Session(engine) as session:
        results = session.add(medias)
        session.commit()
        session.close()
        return {"message" : "Media created successfully" }

def select_media():
    with Session(engine) as session:
        statement = select(MediaCenter)
        results = session.exec(statement)
        return results.all()
        
        
def select_media_user_id(user_id: str):
    with Session(engine) as session:
        statement = select(MediaCenter).where(MediaCenter.user_id == user_id)
        results = session.exec(statement)
        return results.all()
          
        
def search_media_column_value(column: int, value: str):
    statement = select(MediaCenter)
    with Session(engine) as session:
        if (column == 1 ):
            statement = select(MediaCenter).where(MediaCenter.media_id == value)
        elif (column == 2 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == value)
        elif (column == 3 ):
           statement = select(MediaCenter).where(MediaCenter.residential_id == value)
        elif (column == 4 ):
            
           statement = select(MediaCenter).where(MediaCenter.media_type == value)
        elif (column == 5 ):
           statement = select(MediaCenter).where(MediaCenter.file_name == value)
        elif (column == 6 ):
           statement = select(MediaCenter).where(MediaCenter.file_descriptions == value)
        elif (column == 7 ):
           statement = select(MediaCenter).where(MediaCenter.file_extension == value)
        elif (column == 8 ):
           statement = select(MediaCenter).where(MediaCenter.file_quality == value)
        elif (column == 9 ):
           statement = select(MediaCenter).where(MediaCenter.file_url == value)
        elif (column == 10 ):
           statement = select(MediaCenter).where(MediaCenter.thumbnail_url == value)
        elif (column == 11 ):
           statement = select(MediaCenter).where(MediaCenter.reserved_1 == value)
        elif (column == 12 ):
           statement = select(MediaCenter).where(MediaCenter.recerved_2 == value)
         
        results = session.exec(statement)
        return results.all()
        
        
def search_media_manager_column_value(user_id: str, column: int, value: str):
    statement = select(MediaCenter).where(MediaCenter.user_id == user_id)
    with Session(engine) as session:
        if (column == 1 ):
            statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.media_id == value)
        elif (column == 2 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.user_id == value)
        elif (column == 3 ):
           valueint = int(value)
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.residential_id == valueint)
        elif (column == 4 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.media_type == value)
        elif (column == 5 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.file_name == value)
        elif (column == 6 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.file_descriptions == value)
        elif (column == 7 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.file_extension == value)
        elif (column == 8 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.file_quality == value)
        elif (column == 9 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.file_url == value)
        elif (column == 10 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.thumbnail_url == value)
        elif (column == 11 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.reserved_1 == value)
        elif (column == 12 ):
           statement = select(MediaCenter).where(MediaCenter.user_id == user_id, MediaCenter.recerved_2 == value)
         
        results = session.exec(statement)
        return results.all()
        
       
        

def update_media_columns(media : MediaCenterModel):
    with Session(engine) as session:
        statement = select(MediaCenter).where(MediaCenter.media_id == media.media_id)
        results = session.exec(statement)  
        medias = results.all()
        for media1 in medias :
        
            media1.user_id = media.user_id
            media1.residential_id = media.residential_id

            media1.media_type = media.media_type
            media1.file_title = media.file_title
            media1.file_name = media.file_name
            media1.file_descriptions = media.file_descriptions
            media1.file_extension = media.file_extension
            media1.file_quality = media.file_quality
            media1.file_url = media.file_url
            media1.thumbnail_url = media.thumbnail_url
            media1.audioport = media.audioport
            media1.videoport = media.videoport
            media1.reserved_1 = media.reserved_1
            media1.recerved_2 = media.reserved_2
       
            results1 = session.add(media1)
            session.commit()
            session.refresh(media1)
            return {"message" : "Media updated successfully" }
            
            
def delete_media_media_id(user_id: str, column: int, value: int):
    with Session(engine) as session:
        statement = select(MediaCenter).where(MediaCenter.media_id == value)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Media doesn't exist" }
        for media in results1 :
            results2 = session.delete(media)
            session.commit()
        return {"message" : "Media deleted successfully" }
            
def delete_media_residential_id(residential_id: int):
    with Session(engine) as session:
        statement = select(MediaCenter).where(MediaCenter.residential_id == residential_id)
        results = session.exec(statement)
        results1 = results.all()
        if len(results1) == 0 :
            return {"message" : "Media doesn't exist" }
        for media in results1 :
            results2 = session.delete(media)
            session.commit()
        return {"message" : "Media deleted successfully" }
            

