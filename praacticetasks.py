from fastapi import FastAPI
from pydantic import BaseModel

class book(BaseModel):
    title:str
    author:str
    pages:int
    description:str|None=None

books_db=[]

products_app=FastAPI()
@products_app.get("/")
async def root():
    return {'message':"welcome to products page"}

@products_app.get("/users/")
async def get_users(start:int=1,count:int=5):
    usernames=[ "User "+str(i) for i in range(start,count+start)]
    return {"start":start,"count":count,'usernames':usernames}

@products_app.post('/books/')
async def add_book(Book:book):
    books_db.append(Book)
    return Book

@products_app.get('/books/')
async def add_book():
    return {"books":books_db}