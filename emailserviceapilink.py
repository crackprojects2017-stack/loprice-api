#Email services operated by emailservice.py in each api (api, api2 and api3 )needs database of each api to have the same and consistent database
#Due to architec model used with Loprice is that the main api is api.loprice.co.tz which host the most data of the system (all text data and cover images).
#the api2.loprice.co.tz is intended to host all media data (video, audio and images as files) and api3.loprice.co.tz hosts mail service.
#We have build this class to facilitate the update of the user data to all three api's

from fastapi import FastAPI
from starlette.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List
from itemsmodel import EmailSchema, Email
import requests



async def send_signup_mail_linker(email: str, user_id: str, password: str) :
    
    #By deafault digital ocean does not allow all ports for email services so our email api call which reside at api.loprice.co.tz wont work
    #so the hack is to use this linker in the context of api3.loprice.co.tz which support email services. Therefore we make any service or function 
    #which want to call send_signup_mail(par1,par2,par3) to use it through this linker function
 
 
   
    api3 = 'https://api3.loprice.co.tz/signup/email/'
    
    headers = {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      'Access-Control-Allow-Origin': 'https://api3.loprice.co.tz/',
      'Authorization': 'Bearer ' 
    },
    
    data = {
        'email': email,
        'user_id': user_id,
        'password': password,
    }
    
    
    #Send signup email
    try:
        response = requests.post(api3, json=data)

        if response.status_code == 200:
            return {"message" : "Email sent" }
            
        else:
            return {"message" : "Error sending email" }
    except requests.exceptions.RequestException as e:
        print('Error:', e)
        return {"message" : "Error sending email" }
    
    

    



