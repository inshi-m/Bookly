from sqlmodel import SQLModel , Field,Column
from datetime import datetime
from sqlalchemy import Column, String, Date, Integer
from sqlalchemy.orm import declarative_base
import uuid
import sqlalchemy.dialects.postgresql as pg
import uuid
class Book(SQLModel, table=True):
    __tablename__ = "books"

    uid:uuid.UUID = Field(
        sa_column = Column( #sa colum suggest its not pydantic but sql
        pg.UUID,
        nullable = False,
        primary_key=True,
        default=uuid.uuid4
        )
    )
    title:str
    author:str
    publisher:str 
    published_date:str
    page_count:str
    language:str
    created_at:datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now()))
    updated_at:datetime = Field(sa_column=Column(pg.TIMESTAMP, default=datetime.now()))

    def __repr__(self):
        return f"<book {self.title}>"
Base = declarative_base()

class Book(Base):
    __tablename__ = "books"

    uid = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String)
    author = Column(String)
    publisher = Column(String)
    published_date = Column(Date)
    page_count = Column(String)
    language = Column(String)