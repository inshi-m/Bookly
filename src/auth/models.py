#for user auth model we use this file
from sqlmodel import SQLModel,Field,Column
import sqlalchemy.dialects.postgresql as pg
import uuid
from datetime import datetime

class User(SQLModel, table=True ): #this makes it as sql table true part
    __tablename__='users'
    uid : uuid.UUID = Field(
        sa_column = Column( #sa colum suggest its not pydantic but sql
        pg.UUID,
        nullable = False,
        primary_key=True,
        default=uuid.uuid4))
    username:str
    email:str
    first_name:str
    last_name:str
    is_verified:bool = Field(default=False)
    password_hash: str = Field(exclude=True) #exclude makes it hide it
    created_at:datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now()))
    updated_at:datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now()))

def __repr__(self):
    return f"<User {self.username}>"


