import time
from turtle import title
from typing import Optional
from fastapi import Depends, FastAPI, routing,Response,HTTPException,status
from fastapi.params import Body
from pydantic import BaseModel
from random import randrange
import psycopg2
from sqlalchemy.orm import Session
from psycopg2.extras import RealDictCursor
import time

from .import models
from .database import  engine, get_db

models.Base.metadata.create_all(bind=engine)


app = FastAPI()

class Post(BaseModel):
    title: str
    content: str
    published: bool = True
    

class PostPatch(BaseModel):
    title: Optional[str] 
    content: Optional[str] 
    published: Optional[bool] 
    #rating: Optional[int] 

while True:
     
    try:
         
         conn = psycopg2.connect(host = 'localhost', database='fastapi', user='postgres', 
                             password='Pa$$w0rd', cursor_factory=RealDictCursor)
         
         cursor = conn.cursor()
         print("Database connection was succesfull")
         break
    except Exception as e:
          print("connecting to database failed")
          print("error:", e)
          time.sleep(2)
          



my_posts = [{"title":"Raama Title","id":1},{"title":"Sitha","id":2}]

def find_post(id:int):
     for p in my_posts:
          if p["id"] == id:
               return p

def find_index_post(id):
     for i,p in enumerate (my_posts):
          if p['id'] == id:
               return i 
            

@app.get("/")
def read_root():
    return {"Hello": "Sri SithaaRaama"}

'''@app.get("/sqlalchemy")
def test_posts(db:Session = Depends(get_db)):
     posts = db.query(models.Post).all()
     return {"data":posts}'''

@app.get("/posts")
def retrive_posts(db:Session = Depends(get_db)):
    posts = db.query(models.Post).all()
    print(posts)
    return {"data":posts}


@app.post("/posts",status_code=status.HTTP_201_CREATED)
def createpost(post: Post, db: Session =  Depends(get_db)):
        new_post = models.Post(**post.dict())
        db.add(new_post)
        db.commit()
        db.refresh(new_post)
        return {"Succesfully created": new_post}    

@app.get("/posts/{id}")
def get_post(id:int):
    cursor.execute("""SELECT * from posts WHERE id = %s """,(str(id)))
    post = cursor.fetchone()
    if not post:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                             detail=f"Post with id: {id} is not available")
    return {"data":post} 

@app.delete("/posts/{id}",status_code=status.HTTP_204_NO_CONTENT)
def delete_posts(id:int):
     cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""",(str(id)))
     post = cursor.fetchone()
     if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "post with id {id} does not exists")
     return post 
     
     
     
     
@app.put("/posts/{id}")
def update_post(id:int,post:Post):
     cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s where id = %s RETURNING *""",(post.title,post.content,post.published, str(id)))
     updated_post = cursor.fetchone()
     conn.commit() 

                   
     if not updated_post:
          raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail= "User {id} does not exists")
     #post_dict["id"] = id
    
     return {"data":updated_post}

@app.patch("/posts/{id}")
def update_post(id: int, post: PostPatch):
    index = find_index_post(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} does not exist")
    
@app.patch("/posts/{id1}")
def update_post(id: int, post: PostPatch):
    index = find_index_post(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Post with id {id} does not exist")
@app.patch("/posts/{id1123}")
def update_post(id: int, post: PostPatch):
    index = find_index_post(id)
    if index is None:

    existing_post = my_posts[index]

    updated_post = post.dict(exclude_unset=True)  # only take fields provided in the request
    existing_post.update(updated_post)  # update only provided fields
    my_posts[index] = existing_post

    return {"data": existing_post} 
     


 
