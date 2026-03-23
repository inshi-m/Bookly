#allows u to valdiate data from user and then post it to database 

from pydantic import BaseModel , Field
from datetime import datetime
import uuid
#use field for validations in the field
class UserCreateModel(BaseModel):
    first_name:str = Field(max_length=30)
    last_name:str=Field(max_length=30)
    username:str = Field(max_length=20)
    email:str = Field(max_length=40)
    password:str = Field(min_length=6)

class UserModel(BaseModel):
    uid : uuid.UUID
    username:str
    email:str
    first_name:str
    last_name:str
    is_verified:bool 
    password_hash: str = Field(exclude=True) #exclude makes it hide it
    created_at:datetime 
    updated_at:datetime 

