from fastapi import FastAPI
from pydantic import BaseModel
class Item(BaseModel):
    name:str
    description:str|None=None
    price:float
    tax:float|None=None


app=FastAPI()
items= [{"item_name": "Foo"}, {"item_name": "Bar"}, {"item_name": "Baz"}]


@app.get('/')
async def root():
    return {"message":'hello'}


@app.get('/items/')
async def read_item(skip:int=0,limit: int=10):
    return items[skip:skip+limit]

@app.get('/items/{item_id}')
async def display_items(item_id:str,short:bool=False,q:str|None=None):
    item1={"item_id":item_id}
    if q:
        item1.update({'q':q})
    if not short:
         item1.update(
            {"description": "This is an amazing item that has a long description"}
        )
    return item1

@app.post("/items/")
async def create_item(item:Item):
    items.append(item)
    return item
