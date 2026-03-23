from fastapi import FastAPI
from src.books.routes import book_router
from contextlib import asynccontextmanager
from src.auth.routers import auth_router
from src.db.main import init_db

@asynccontextmanager #to determine lifespan of an application and when it runs and ends
async def life_span(app:FastAPI):
    print(f"Server is starting ....")
    await init_db()
    yield #determines what runs first and what second thats why in between
    print(f"Server is stopping rn...")



version = "v1" #api versioning ca be done this way

app =FastAPI(

    version = version,
    title = "Bookly",
    description="RestAPI For a Book Service",
    lifespan=life_span
) #use app instance to add all other router endpoints
app.include_router(book_router, prefix=f"/api/{version}/books", tags=['books'])#get that router linked here to bring together similar endpoints in one place  , prefix suggests one end point to access all router enfpoints
app.include_router(auth_router,prefix=f"/api/{version}/auth", tags=['auth'])