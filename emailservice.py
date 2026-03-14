#This file is intended to operates on the api3.loprice.co.tz which means you should update the data on the databasese frequently which
#resided to api3.loprice.co.tz to be the same and consistent with all api's which are api.loprice.co.tz and api2.loprice.co.tz. 
#For example in development or when yoo want to make some changes on the archtech you might find error like user doent exist which some times 
#may be true that the user doest exist in database resided at api3.loprice.co.tz who is present in database which reside at api.loprice.co.tz
#or api2.loprice.co.tz
#Keep in mind that when you deal with this file the contex is that you are in api3.loprice.co.tz, the mail service api
#If yoo want any data to be updated in other api, ie, api and api2 in relation to this class, ie, api3, put your code on the emailserviceapilink.py

from fastapi import FastAPI, BackgroundTasks
from starlette.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List
from itemsmodel import EmailSchema, Email
from usercrud import validate_user_user_id, reset_user_user_id
from lopriceauthentication import get_random_string
from usercrudapilink import reset_user_user_id_linker
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


mail_username = os.getenv("MAIL_USERNAME")
mail_password = os.getenv("MAIL_PASSWORD")

conf = ConnectionConfig(
    MAIL_USERNAME = mail_username,
    MAIL_PASSWORD = mail_password,
    MAIL_FROM = "accounts@loprice.co.tz",
    MAIL_PORT = 587,
    MAIL_SERVER = "relay.mailbaby.net",
    MAIL_FROM_NAME="Loprice",
    MAIL_STARTTLS = True,
    MAIL_SSL_TLS = False,
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = False
)




#Send signup mail from api3 to leverage mail service
async def send_signup_mail(email: str, user_id: str, password: str, background_tasks: BackgroundTasks) :
    
    
    html = f"""

                  <p>Habari {email}</p>
                  <p>
                  <p>Aksante kwa kulipia akaunti ya huduma na tunakukaribisha sana kupata huduma kutoka katika kampuni yetu!</p>
                  <p>Tumia viambatanisho hivi kila unapotaka kuingia katika akaunti yako na kupata huduma.Tunakushauri kubadiri neno siri hili la kuanzia ili kutunza usiri wa akaunti yako</p>
                  <br>1. Akaunti yako : {user_id}
                  <br>3. Neno siri : {password}
                  <p>
                  <p>Kwa makazi na nyumba tembelea <a href="https://company.loprice.co.tz">company.loprice.co.tz</a>)
                  <p>Kwa watunza nyumba tembelea <a href="https://manager.loprice.co.tz">manager.loprice.co.tz</a>)
                  <p>

            """

    message = MessageSchema(
        subject="Loprice Limited Service Account Credentials",
        recipients=[ email ],
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    background_tasks.add_task(fm.send_message, message)
    return True
   
   
   #Reset user password from api3 to leverage mail service
async def send_password_reset_mail(email: str, user_id: str, password: str, background_tasks: BackgroundTasks) :
    
    #Find the user 
    users = validate_user_user_id(user_id)
    
    #and validate request id
    if len(users) == 0 :
        return {"message" : "User doesn't exist" }
        
    #and validate request email
    user = users[0]
    if not (user.email == email) :
        return {"message" : "Email doesn't match with the one you used to open your account" }
        
    #Generate random string  
    pwdtoken = get_random_string(8)
    
        
    
    resetsuccess = reset_user_user_id(user_id, pwdtoken)
    if (resetsuccess == False ) :
        return {"message" : "Password reset failed" }
        
        

    html = f"""

                  <p>Habari {email }</p>
                  <p>
                  <p>Tumepokea ombi la kubadiri neno siri la akaunti yako!</p>
                  <p>Tumia viambatanisho hivi vipya kuingia katika akaunti yako na kupata huduma.</p>
                  <p>Tunakushauri kubadiri neno siri hili la kuanzia ili kutunza usiri wa akaunti yako</p>
                  <br>1. Akaunti yako : {user_id}
                  <br>3. Neno siri : {pwdtoken}
                  <p>
                  <p>Kwa makazi na nyumba tembelea <a href="https://company.loprice.co.tz">company.loprice.co.tz</a>)
                  <p>Kwa watunza nyumba tembelea <a href="https://manager.loprice.co.tz">manager.loprice.co.tz</a>)
                  <p>

            """

    message = MessageSchema(
        subject="Loprice Account Password Reset Response",
        recipients=[ email ],
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    background_tasks.add_task(fm.send_message, message)
    return {"message": "Password reset successfully! Check your email"}
    
    
    
   