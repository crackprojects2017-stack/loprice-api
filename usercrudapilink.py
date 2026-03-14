from fastapi import FastAPI
from starlette.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel
from typing import List
from itemsmodel import EmailSchema, Email, UserModel
import requests


async def create_user3_linker3(user: UserModel) :
    
    #This api linker is intended to run originally on api.loprice.co.tz to instruct 
    #api3.loprice.co.tz to cteate this user also in the api and send a notification email to users email. since our database is Sqlite
    #Which means copy should be distributed to all api's)
 
 

    api3 = 'https://api3.loprice.co.tz/user/linker/'
    
    headers = {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      'Access-Control-Allow-Origin': 'https://api.loprice.co.tz/',
      'Authorization': 'Bearer ' 
    },
    
    
    #Send create user api3
    try:
        
        response = requests.post(api3, json=user)

        if response.status_code == 200:
            return response.json()
           # usersuccess = response.json()
           # if (usersuccess == False ) :
           #     return False
        else:
            return response.json()
            #return False         
    except requests.exceptions.RequestException as e:
        print('Error:', e)
        return False         
    
    

        
async def create_user3_linker2(user: UserModel) :
    
    #This api linker is intended to run originally on api.loprice.co.tz to instruct 
    #api3.loprice.co.tz to cteate this user also in the api. since our database is Sqlite
    #Which means copy should be distributed to all api's)
 
 
    api2 = 'https://api2.loprice.co.tz/user/linker/'

    
    headers = {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      'Access-Control-Allow-Origin': 'https://api3.loprice.co.tz/',
      'Authorization': 'Bearer ' 
    },
    

    #Create user in api2 also dont quit here
    #Send create user in api2
    try:
        respons2 = requests.post(api2, json=user)

        if response.status_code == 200:
            return response.json()
            #if (usersuccess == False ) :
            #    return False 
            #return True            
        else:
            return response.json()
            #return False
    except requests.exceptions.RequestException as e:
        print('Error:', e)
        return False

        
        
     
     
     
     
async def reset_user_user_id_linker(user_id: str, password: str, pwdtoken: str) :
    
    
    #The password reset should be done in three api's and we assume the contex is we are in api3, threfore we should call password
    #reset to api and api2. yu may change when the context change because we dont want to complecate coding case of all context dinamic change
    
    
    #Get token
    #access_token = login_by_user_jid2(user_id, password)
    if (access_token == False ) :
        return False
        
        
    api = 'https://api.loprice.co.tz/reset/user/password/linker/'
    api2 = 'https://api2.loprice.co.tz/reset/user/password/linker/'
    
    headers = {
      'Content-Type': 'application/json',
      'Accept': 'application/json',
      'Access-Control-Allow-Origin': 'https://api3.loprice.co.tz/',
      'Authorization': f'Bearer '
    },
    
    data = {
        'email': '',
        'user_id': user_id,
        'password': pwdtoken,
    }
    
    
    #Reset api.loprice.co.tz user password
    try:
        response = requests.post(api, json=data, headers=headers)

        if response.status_code == 200:
            resetsuccess = response.json()
            if (resetsuccess == False ) :
                return False
        else:
            print('Error:', response.status_code)
            return False
    except requests.exceptions.RequestException as e:
        print('Error:', e)
        return False
    
    

    #Reset api2.loprice.co.tz user password
    try:
        response = requests.post(api2, json=data, headers=headers)

        if response.status_code == 200:
            resetsuccess = response.json()
            if (resetsuccess == False ) :
                return False
        else:
            print('Error:', response.status_code)
            return False
    except requests.exceptions.RequestException as e:
        print('Error:', e)
        return False
        
        
    return True