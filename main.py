from typing import Annotated

from fastapi import Depends, HTTPException, status 
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi import FastAPI, File, UploadFile, Form, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from itemsmodel import UserModel,SignUpUserModel, UserUpdateIdModel, PersonalInformationModel, TransactionAccountModel, TransactionHistoryModel, TransactionHistorySearchModel, EmployeeModel, ResidentialModel, ResidentialSearchModel, ResidentialSearchModel2, ResidentialAvailabilityModel, ResidentialDeleteModel, TenantModel, MediaCenterModel, MediaCenterSearchModel, MediaCenterSearchModel2, StreamModel, EmailSchema, Email
from usercrud import create_user, create_user2, select_user, select_user_user_id, select_user_column_value, update_user_user_id, admin_update_user, reset_user_user_id, delete_user
from personalinformationcrud import create_personal_info, select_personal_info, select_personal_info_user_id, update_personal_info, update_personal_info_user_id, delete_personal_info
from residentialcrud import create_residential, select_residential, select_residential_user_id, select_residential_manager_column_value, select_residential_column_value, update_residential_columns, update_residential_manager_columns, check_residential_availability_status, delete_residential
from transactionhistorycrud import create_transaction, select_transaction, select_transaction_user_id, select_transaction_column_value, delete_transaction
from employeecrud import create_employee, select_employee, select_employee_employee_id, select_employee_user_id, update_employee_columns, delete_employee, delete_employee_user_id
from mediacentercrud import create_media, select_media, select_media_user_id, update_media_columns, search_media_column_value, search_media_manager_column_value, delete_media_media_id
from lopriceauthentication import login_by_user_jid, verify_citizen, verify_manager, verify_manager2, verify_employee, verify_admin, verify_owner, verify_publickey2, create_tmp_user, select_tmp_user, delete_tmp_user
#from lopricegstreamer import streamerapplication, streamerapplication2
from emailservice import send_signup_mail, send_password_reset_mail
import shutil



description = """
Loprice API for real estate listings. 🚀

"""



app = FastAPI(

    title="Loprice API",
    description=description,
    summary="Home of mult-talent for better society",
    version="0.0.1",
    terms_of_service="https://loprice.co.tz",
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },

)



app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True
)
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")




@app.get("/")
async def loprice():
    return {"message": "Wellcome to LOPRICE API"}
    
@app.post("/token") #dependencies=[Depends(verify_publickey2)]
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()]):
    result = login_by_user_jid(form_data)
    return result
    
@app.post("/uploadfile/", dependencies=[Depends(verify_manager)])
async def upload_file(file: UploadFile):
    path = f"/var/www/manager.loprice.co.tz/html/media/cover/{file.filename}"
    with open(path, 'w+b') as file1:
        shutil.copyfileobj(file.file, file1)
    return {"message": "File saved successfull"}

@app.post("/uploadfile2/", dependencies=[Depends(verify_manager)])
async def upload_file(file: UploadFile):
    path = "";
    if "video" in file.content_type:
        path = f"/var/www/manager.loprice.co.tz/html/media/streams/{file.filename}"
    elif "audio" in file.content_type:
        path = f"/var/www/manager.loprice.co.tz/html/media/audios/{file.filename}"
    elif "image" in file.content_type:
        path = f"/var/www/manager.loprice.co.tz/html/media/thumbnails/{file.filename}"
    with open(path, 'w+b') as file1:
        shutil.copyfileobj(file.file, file1)
    return {"message": "File saved successfull"}
    
@app.post("/streamming/", dependencies=[Depends(verify_citizen)])
async def stream_file(stream: StreamModel):
    result = await streamerapplication(stream)
    return result
    
@app.post("/streamming2/", dependencies=[Depends(verify_citizen)])
async def stream_file2(stream: StreamModel):
    path = f"/var/www/manager.loprice.co.tz/html/media/streams/{stream.filename}"
    async with aiofiles.open(path, 'rb') as file:
        while chunk := await file.read(1024):
            yield StreamingResponse(chunk, media_type="video/mp4")
  
   #EMAIL
#api3.loprice.co.tz context
@app.post("/reset/user/password/email", dependencies=[Depends(verify_publickey2)])
async def _send_password_reset_mail(email: Email, background_tasks: BackgroundTasks) :
    result = await send_password_reset_mail(email.email, email.user_id, email.password, background_tasks)
    return result
    
  #USER URLS
  #We restict the user from creating their accounts direct and instead they create a temporary account and 
  #Admin may use this temporary user to create a user thats has all the users preveledges. Since accounts 
  #is a source of fund to the organization we have to control account creation in order to earn revenew. 
@app.post("/tmp/user/", dependencies=[Depends(verify_publickey2)])
async def create_tmp_sign_up_user(user2: SignUpUserModel):
    result = create_tmp_user(user2.user_id, user2.email, user2.password, user2.user_type, user2.trx_ref)
    return result

#This is used by a user that is admin. In the organisation this user have given the mandate to create 
#users with all preveledges and access levels
@app.post("/user/", dependencies=[Depends(verify_admin)])
async def _create_user(user: UserModel, background_tasks: BackgroundTasks):
    result = create_user(user)
    if (result['message'] == "User created successfully"):
        result2 = await send_signup_mail(user.email, user.user_id, user.password, background_tasks)
    return result
    
#This user have given the capacity to create accounts. This may be an agent or sales person
#who have been given the mandate to sell accounts and get commision from the company's servuice accounts
#Be mindful that this is one of the strategy to funding the company capital. In case there is no need for this company you may discontinue it
@app.post("/user2/", dependencies=[Depends(verify_manager2)])
async def _create_user2(user: UserModel, background_tasks: BackgroundTasks):
    result = create_user2(user)
    if (result['message'] == "User created successfully"):
        result2 = await send_signup_mail(user.email, user.user_id, user.password, background_tasks)
    return result
    
@app.post("/users/", dependencies=[Depends(verify_admin)])
async def select_all_users():
        results = select_user()
        return results
        
@app.post("/tmp/users/", dependencies=[Depends(verify_admin)])
async def select_all_tmp_users():
        results = select_tmp_user()
        return results

@app.post("/user/{user_id}/", dependencies=[Depends(verify_admin)])
async def select_user_by_id(user_id:str):
    results = select_user_user_id(user_id)
    return results

@app.post("/search/user/{column}/", dependencies=[Depends(verify_admin)])
async def _select_user_column_value(user: UserUpdateIdModel):
    results = select_user_column_value(user.column, user.value)
    return results


@app.post("/update/user/{user_id}/", dependencies=[Depends(verify_admin)])
async def update_user_by_id(user: UserUpdateIdModel):
        result = update_user_user_id(user.user_id, user.column, user.value)
        return result
        
@app.post("/update/user/password/", dependencies=[Depends(verify_citizen)])
async def update_user_password(user: UserUpdateIdModel):
        result = update_user_user_id(user.user_id, 4 , user.value)
        return result
        
@app.post("/admin/update/user/", dependencies=[Depends(verify_admin)])
async def _admin_update_user(user: UserModel):
        result = admin_update_user(user)
        return result

@app.post("/delete/tmp/user/{user_id}/", dependencies=[Depends(verify_admin)])
async def delete_tmp_user_by_id(user: UserUpdateIdModel):
    result = delete_tmp_user(user.user_id)
    return result

@app.post("/delete/user/{user_id}/", dependencies=[Depends(verify_admin)])
async def delete_user_by_id(user: UserUpdateIdModel):
    result = delete_user(user.user_id)
    return result
    




#PERSONAL INFORMATIONS URLS
@app.post("/info/", dependencies=[Depends(verify_citizen)])
async def _create_personal_info(info: PersonalInformationModel):
    results = create_personal_info(info)
    return results

@app.post("/infos/", dependencies=[Depends(verify_citizen)])
async def select_all_personal_info():
    results = select_personal_info()
    return results

@app.post("/info/{user_id}/", dependencies=[Depends(verify_citizen)])
async def select_personal_info_by_user_id(user_id: str):
    results = select_personal_info_user_id(user_id)
    return results

@app.post("/update/info/columns/", dependencies=[Depends(verify_citizen)])
async def update_personal_info_columns(info: PersonalInformationModel):
    results = update_personal_info(info)
    return results

@app.post("/update/info/column/{user_id}/", dependencies=[Depends(verify_citizen)])
async def update_personal_info_column_by_user_id(user: UserUpdateIdModel):
    results = update_personal_info_user_id(user.user_id, user.column, user.valuetoupdate)
    return results

@app.post("/delete/info/{user_id}/", dependencies=[Depends(verify_citizen)])
async def delete_personal_info_by_user_id(user_id: str):
    results = delete_personal_info(user_id)
    return results





#RESIDENTIAL URLS
@app.post("/residential/", dependencies=[Depends(verify_manager)])
async def _create_residential(residential: ResidentialModel):
    results = create_residential(residential)
    return results
    
@app.post("/residentials/", dependencies=[Depends(verify_citizen)])
async def select_all_residential():
    results = select_residential()
    return results

@app.post("/residentials2/", dependencies=[Depends(verify_publickey2)])
async def select_all_residential2():
    results = select_residential()
    return results
    
 #Displays all manager portifolio by using user_id
@app.post("/residential/manager/{user_id}/", dependencies=[Depends(verify_manager)])
async def select_residential_by_user_id(user: UserUpdateIdModel):
    results = select_residential_user_id(user.user_id)
    return results
    
#Filters and displays all residentials by using residentials columns
@app.post("/search/residentials/{column}/", dependencies=[Depends(verify_citizen)])
async def search_residential_column_value(search: ResidentialSearchModel):
    results = select_residential_column_value(search.column, search.value)
    return results
    
#Filters and displays residentials by using residentials columns for unregistered user
@app.post("/search2/residentials/{column}/", dependencies=[Depends(verify_publickey2)])
async def search_residential_column_value(search: ResidentialSearchModel):
    results = select_residential_column_value(search.column, search.value)
    return results
    
#Filters and displays all manager portifolio by using residentials columns
@app.post("/search/residentials/manager/{column}/", dependencies=[Depends(verify_manager)])
async def search_residential_manager_column_value(search: ResidentialSearchModel2):
    results = select_residential_manager_column_value(search.user_id, search.column, search.value)
    return results 
    
#Admin and Owners can update all residentials columns table
@app.post("/update/residential/columns/", dependencies=[Depends(verify_admin)])
async def _update_residential_columns(residential: ResidentialModel):
    results = update_residential_columns(residential)
    return results
    
#Manager can update all residentials columns table except for a user who created the residential (This means managers can not tranfer or being given a residential)
@app.post("/update/residential/manager/columns/", dependencies=[Depends(verify_manager)])
async def _update_residential_manager_columns(residential: ResidentialModel):
    results = update_residential_manager_columns(residential)
    return results
    
#All users can update residential availability
@app.post("/check/residential/availability/", dependencies=[Depends(verify_citizen)])
async def _check_residential_availability_status(residential: ResidentialAvailabilityModel):
    results = check_residential_availability_status(residential)
    return results

#Manager can only delete hi/her residential. Admins and owners can delete any residential
@app.post("/delete/residential/{residential_id}/", dependencies=[Depends(verify_manager)])
async def delete_residential_by_residential_id(residential: ResidentialDeleteModel):
    results = delete_residential(residential.user_id, residential.residential_id)
    return results



#TRANSACTION URLS
@app.post("/transaction/", dependencies=[Depends(verify_citizen)])
async def _create_transaction(transaction: TransactionHistoryModel):
    results = create_transaction(transaction)
    return results

@app.post("/transaction2/", dependencies=[Depends(verify_publickey2)])
async def _create_transaction2(transaction: TransactionHistoryModel):
    results = create_transaction(transaction)
    return results

@app.post("/transactions/", dependencies=[Depends(verify_citizen)])
async def select_all_transaction():
    results = select_transaction()
    return results

@app.post("/transaction/{user_id}/", dependencies=[Depends(verify_citizen)])
async def select_transaction_by_user_id(user_id: str):
    results = select_transaction_user_id(user_id)
    return results
    
@app.post("/search/transaction/{column}/", dependencies=[Depends(verify_admin)])
async def search_transaction_column_value(search: TransactionHistorySearchModel):
    results = select_transaction_column_value(search.column, search.value)
    return results

@app.post("/delete/transaction/{user_id}/", dependencies=[Depends(verify_citizen)])
async def delete_transaction_by_user_id(user_id: str):
    results = delete_transaction(user_id)
    return results





#EMPLOYEE URLS
@app.post("/employee/", dependencies=[Depends(verify_citizen)])
async def _create_employee(employee: EmployeeModel):
    results = create_employee(employee)
    return results

@app.post("/employees/", dependencies=[Depends(verify_citizen)])
async def select_all_employee():
    results = select_employee()
    return results

@app.post("/employee/with/{user_id}/", dependencies=[Depends(verify_citizen)])
async def select_employee_by_user_id(user_id: str):
    results = select_employee_user_id(user_id)
    return results

@app.post("/employee/in/{employee_id}/", dependencies=[Depends(verify_citizen)])
async def select_employee_by_employee_id(employee_id: int):
    results = select_employee_employee_id(employee_id)
    return results

@app.post("/update/employee/columns/", dependencies=[Depends(verify_citizen)])
async def _update_employee_columns(employee: EmployeeModel):
    results = update_employee_columns(employee)
    return results

@app.post("/delete/employee/{employee_id}/", dependencies=[Depends(verify_citizen)])
async def delete_employee_by_employee_id(employee_id: int):
    results = delete_employee(employee_id)
    return results
    
@app.post("/delete/employee/{user_id}/", dependencies=[Depends(verify_citizen)])
async def delete_employee_by_user_id(user_id: str):
    results = delete_employee_user_id(user_id)
    return results






#MEDIA URLS
@app.post("/medium/", dependencies=[Depends(verify_manager)])
async def _create_media(media: MediaCenterModel):
    results = create_media(media)
    return results

@app.post("/media/", dependencies=[Depends(verify_citizen)])
async def select_all_media():
    results = select_media()
    return results

@app.post("/media/with/{user_id}/", dependencies=[Depends(verify_citizen)])
async def select_media_by_user_id(media: MediaCenterSearchModel2):
    results = select_media_user_id(media.user_id)
    return results
    
@app.post("/search/media/{column}/", dependencies=[Depends(verify_citizen)])
async def _search_media_column_value(search: MediaCenterSearchModel):
    results = search_media_column_value(search.column, search.value)
    return results
    
@app.post("/search2/media/{column}/", dependencies=[Depends(verify_publickey2)])
async def _search2_media_column_value(search: MediaCenterSearchModel):
    results = search_media_column_value(search.column, search.value)
    return results
    
@app.post("/search/media/manager/{column}/", dependencies=[Depends(verify_manager)])
async def _search_media_manager_column_value(search: MediaCenterSearchModel2):
    results = search_media_manager_column_value(search.user_id, search.column, search.value)
    return results

@app.post("/update/media/columns/", dependencies=[Depends(verify_manager)])
async def _update_media_columns(media: MediaCenterModel):
    results = update_media_columns(media)
    return results

@app.post("/delete/media/with/{user_id}/", dependencies=[Depends(verify_manager)])
async def _delete_media_media_id(remove: MediaCenterSearchModel2):
    results = delete_media_media_id(remove.user_id, remove.column, remove.value)
    return results

