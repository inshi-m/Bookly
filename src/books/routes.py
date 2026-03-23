
from fastapi import APIRouter
from fastapi import FastAPI, status
from fastapi.exceptions import HTTPException
from fastapi import Depends
from src.books.service import BookService
from src.books.book_data import books
from sqlmodel.ext.asyncio.session import AsyncSession
from src.db.main import get_session
from src.books.schemas import Book, BookUpdateSchema, BookCreateModel
from typing import List  

book_router=APIRouter() #more organised for various sub s instead of using one main app , use for various objects and hierachy struct
book_service=BookService()

@book_router.get('/',response_model=List[Book]) #set this to change the way objects are perceived or viewed
async def get_all_books(session:AsyncSession= Depends(get_session)):
    books=await book_service.get_all_books(session)
    return books 

@book_router.post('/', status_code=status.HTTP_201_CREATED, response_model=Book)
async def create_a_book(book_data:BookCreateModel,session:AsyncSession= Depends(get_session)) -> dict:
    new_book=await book_service.create_book(book_data,session)
    return new_book


@book_router.get('/{book_uid}', response_model=Book)
async def get_book(book_uid:str,session:AsyncSession= Depends(get_session)) -> dict: 
    book = await book_service.get_book(book_uid,session)

    if book:
        return book
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="BOOK NOT FOUND") 

@book_router.patch('/{book_uid}',response_model=Book) #to update the only required data
async def update_book(book_uid:str,book_update_data:BookUpdateSchema,session:AsyncSession= Depends(get_session)) -> dict:
    updated_book =await book_service.update_book(book_uid,book_update_data,session)

    if updated_book is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book Not Available")
    else:
        return updated_book




@book_router.delete('/{book_uid}', status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_uid:str,session:AsyncSession= Depends(get_session)):

    book_to_delete = await book_service.delete_book(book_uid,session)

    if book_to_delete is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not there to delete")
    else:
        return {}
    
