from fastapi import FastAPI, Response, status, HTTPException, Depends
from fastapi.params import Body
from pydantic import BaseModel
from typing import Optional
from random import randrange
import psycopg2
from psycopg2.extras import RealDictCursor
import time

from sqlalchemy.orm import Session
from . import model
from .database import engine
from .database import SessionLocal

model.Base.metadata.create_all(bind = engine)

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# pydantic model ( does all the validation )
class Post(BaseModel):
    title : str
    content : str
    published : bool = True
    # rating : Optional[int] = None

while True:
    try:
        conn = psycopg2.connect(host ='localhost', database='FastApi', user='postgres', password='prajay14', cursor_factory=RealDictCursor)
        cursor = conn.cursor()
        print("database connection was established ")
        break

    except Exception as error:
        print("connection to database failed")
        print("Error: ", error)
        time.sleep(5)


#-----------------------------------
# Database 
my_posts = [{"title" : " title of post", "content": "content of post 1" , "id" : 1},
            {"title" :"fav food", "content":"i like pizza", "id" :2}]

def Find_Posts(id):
    for p in my_posts:
        if p ["id"] == id:
            return p

def find_index_path(id):
    for i , p in enumerate(my_posts):
        if p['id'] == id:
            return i
# Practice implementation
#------------------------------------------

# Request get method url :"/" 
@app.get("/")
def root():
    return{"message" : "hello world"}


# Testing purpose 
@app.get("/sqlalchemy")
def test_posts(db:Session = Depends(get_db)):
    return {"status" : "Success"}



# All posts
@app.get("/posts")
def get_posts():
    cursor.execute("""SELECT * FROM posts """)
    post = cursor.fetchall()

    return { "data" : post}


# @app.post("/createposts")
# def create_posts(payload: dict = Body(...)):
#     print(payload)

#     # sending the data within the postman request 
#     # return { "new" : "Successfully got the posts"}

#     # extracting the data and send it right back to the user 
#     return { "new_post" : f"titile {payload['title']} content {payload['content']}"} 



# Using pydantic to define the base schema of data 
# Title str, content str 


# Create a post
@ app.post("/posts", status_code=status.HTTP_201_CREATED)
def create_Posts( post : Post):

    # print(new_post.title)
    # print(new_post.published)
    # # if Want to convert pydantic model to dict 
    # post_dict = post.dict()
    # post_dict["id"] = randrange(0, 10000000000)
    # my_posts.append(post_dict)
    # print(my_posts)


    cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s) RETURNING * """, (post.title, post.content, post.published))
    # %s are just placeholder for char variying 

    # we need to commit the changes in postgres
    conn.commit()
    new_post = cursor.fetchone()
    return { "data" :  new_post }


# get the individual Posts 
@app.get("/posts/{id}")
def get_post(id : int , response: Response): # With validation , that the entered value is always int 
    
    # post = Find_Posts(id)
    
    cursor.execute(""" SELECT * FROM posts WHERE id = %s""" ,(str(id)) )        # Path parameter must be in string 
    post = cursor.fetchone()
    
    if not post:
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"message" :f"post with id {id} was not found"}
        
        raise HTTPException(status_code= status.HTTP_404_NOT_FOUND , detail=f"post with id {id} was not found")
    
    return {"post_detail" : post}


# order matters, the two request /id and /latest contradict with each other, /{id} should be first in order 
# @app.get("/posts/latest")
# def get_latest_posts():
#     post = my_posts[len(my_posts)-1]
#     return {"detail" : post}


# Delete a post 
@app.delete("/posts/{id}" ,status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int):
    # Deleting post
    # index = find_index_path(id)

    cursor.execute("""DELETE FROM posts WHERE id = %s RETURNING *""", (str(id)),)
    deleted_post = cursor.fetchone()
    conn.commit()


    if deleted_post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with {id} does not exist")

    return Response(status_code=status.HTTP_204_NO_CONTENT)



# Update a post 
@ app.put("/posts/{id}")
def update_post(id :int, post : Post):

    cursor.execute("""UPDATE posts SET title = %s, content = %s, published = %s WHERE id = %s RETURNING*""", (post.title, post.content, post.published, str(id)))
    updated_post = cursor.fetchone()
    conn.commit()

    if updated_post == None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with {id} does not exist")
    
    # post_dict =post.dict() 
    # post_dict['id'] = id
    # my_posts[index] = post_dict

    return {"data" : updated_post}




