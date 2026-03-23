from sqlmodel import create_engine , text , SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.orm import sessionmaker
# from src.config import config_prod
async_engine = AsyncEngine(
    create_engine(
    url = "postgresql+asyncpg://booklydb_owner:npg_vMVI6if9bPXJ@ep-icy-glade-a5uipam8-pooler.us-east-2.aws.neon.tech/booklydb",
    echo = True ))

async def init_db():
     #init or test the database connnection
     async with async_engine.begin() as conn:
          from src.books.models import Book
          await conn.run_sync(SQLModel.metadata.create_all) #to run all new create commands exec

async def get_session()->AsyncSession: #make a return of async session
     Session = sessionmaker(
          
          bind=async_engine,
          class_=AsyncSession,
          expire_on_commit=False

     ) #bind it to one engine
     async with Session() as session:
          yield session
        
get_session()


