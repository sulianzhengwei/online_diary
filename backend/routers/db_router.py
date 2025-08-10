from fastapi import APIRouter, Depends,HTTPException,status
from mysql.connector import cursor
from pydantic import BaseModel
from .db import get_db
import json
import uuid
from .auth import create_user_token,get_user_token
import jwt

class LoginRequest(BaseModel):
   username:str
   password:str

class UploadDiaryRequest(BaseModel):
   token: str
   title: str
   date: str
   content: str

class EditDiaryRequest(BaseModel):
   id:int
   title:str
   content:str
   created_at:str

class UploadPostRequest(BaseModel):
   token: str
   title: str
   date: str
   content: str
   tag: str

class EditPostRequest(BaseModel):
   id:int
   title:str
   content:str
   created_at:str
   tag:str

router = APIRouter()

# def get_db(db: cursor.MySQLCursor = Depends(get_db)):
#     return db

#登录
@router.post("/Login")
async def Login(login_data:LoginRequest,db:cursor.MySQLCursor=Depends(get_db)):
   query="select * from user where username=%s and password=%s"
   
   try:
       db.execute(query,(login_data.username,login_data.password))
       result = db.fetchall()
       # 检查用户是否存在
       if not result:
         raise HTTPException(
         status_code=status.HTTP_401_UNAUTHORIZED,
         detail="用户名或密码错误"
       )
       token=create_user_token({"username":login_data.username})
       return{
           "token":token,
           "status":200,
            "message": "登录成功",
       }
   except Exception as e:
        # 处理数据库异常
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"登录失败: {str(e)}"
        )

#注册
@router.post('/Regist')
async def Regist(regist_data:LoginRequest,db:cursor.MySQLCursor=Depends(get_db)):
    query="select * from user where username=%s"
    db.execute(query,(regist_data.username,))
    search_result=db.fetchone()
    if not search_result:
       try:
         query1=f"insert into user(username,password,role) values(%s,%s,'user')"
         db.execute(query1,(regist_data.username,regist_data.password))
         db.execute("COMMIT")
         return{"status":200,"message":"注册新用户成功！"}
       except Exception as e:
         raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="注册失败!"
           )
    else:
       raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户已存在"
        )

       
    
       
       
@router.get("/userInfo/{token}")
async def get_users(token:str):
   try: 
    username = get_user_token(token).get("username")

    if username:
        return {"username": username}
    else:
        return {"error": "User not found"}
    
   except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token has expired"
        )
   
    
@router.post("/uploaddiary")
async def upload_diary(diary_data: UploadDiaryRequest, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        # 验证用户token
        user_data = get_user_token(diary_data.token)
        username = user_data.get("username")        
        # 插入日记数据
        query = "INSERT INTO diary_log (username,title,content,created_at) VALUES (%s, %s, %s, %s)"
        db.execute(query, (username,diary_data.title,diary_data.content,diary_data.date ))
        db.execute("COMMIT")        
        return {"status": 200, "message": "日记上传成功"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"日记上传失败: {str(e)}"
        )
   
@router.get("/getdiary/{username}")
async def get_diary(username: str, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "SELECT * FROM diary_log WHERE username = %s"
        db.execute(query, (username,))
        result = db.fetchall()
        
        if not result:
            return {"status": 404, "message": "No diary entries found for this user"}
        
        diaries = [{"id": row[0], "title": row[2], "content": row[3], "created_at": row[4]} for row in result]
        return {"status": 200, "diaries": diaries}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching diaries: {str(e)}"
        )

@router.post("/editDiary")
async def edit_diary(edit_data:EditDiaryRequest,db:cursor.MySQLCursor=Depends(get_db)):
    try:
       query="update diary_log set title=%s, content=%s, created_at=%s where id=%s"
       db.execute(query,(edit_data.title,edit_data.content,edit_data.created_at,edit_data.id))
       db.execute("COMMIT")
       return{"status":200, "message":"日记更改成功"}
    except Exception as e:
       raise HTTPException(
          status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
          detail="日记更改失败！"
       )
   
@router.delete("/deleteDiary/{diary_id}")
async def delete_diary(diary_id: int, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "DELETE FROM diary_log WHERE id =%s"
        db.execute(query, (diary_id,))
        db.execute("COMMIT")
        
        if db.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="没找到该日记"
            )
        
        return {"status": 200, "message": "日记成功删除"}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"网络错误: {str(e)}"
        )


@router.post("/uploadpost")
async def uploadpost(post_data: UploadPostRequest, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        # 验证用户token
        user_data = get_user_token(post_data.token)
        username = user_data.get("username")        
        # 插入日记数据
        query = "INSERT INTO post (username,title,content,created_at,tag) VALUES (%s, %s, %s, %s, %s)"
        db.execute(query, (username,post_data.title,post_data.content,post_data.date,post_data.tag))
        db.execute("COMMIT")        
        return {"status": 200, "message": "帖子发布成功"}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"帖子发布失败: {str(e)}"
        )
    

@router.get("/getallpost")
async def getallpost(db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "SELECT * FROM post"
        db.execute(query)
        result = db.fetchall()
        
        if not result:
            return {"status": 404, "message": "No posts found"}
        
        posts = [{"id": row[0], "username": row[1], "title": row[2], "content": row[3], "created_at": row[4], "tag": row[5]} for row in result]
        return {"status": 200, "posts": posts}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching posts: {str(e)}"
        )
    
@router.get("/getpostbytag/{tag}")
async def getpostbytag(tag: str, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "SELECT * FROM post WHERE tag = %s"
        db.execute(query, (tag,))
        result = db.fetchall()
        
        if not result:
            return {"status": 404, "message": "No posts found for this tag"}
        
        posts = [{"id": row[0], "username": row[1], "title": row[2], "content": row[3], "created_at": row[4], "tag": row[5]} for row in result]
        return {"status": 200, "posts": posts}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching posts: {str(e)}"
        )
    
@router.get("/getpostbyusername/{username}")
async def getpostbyusername(username: str, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "SELECT * FROM post where username = %s"
        db.execute(query,(username,))
        result = db.fetchall()
        
        if not result:
            return {"status": 404, "message": "No posts found"}
        
        posts = [{"id": row[0], "username": row[1], "title": row[2], "content": row[3], "created_at": row[4], "tag": row[5]} for row in result]
        return {"status": 200, "posts": posts}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error fetching posts: {str(e)}"
        )

@router.delete("/deletepost/{post_id}")
async def deletepost(post_id: int, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "DELETE FROM post WHERE id = %s"
        db.execute(query, (post_id,))
        db.execute("COMMIT")
        
        if db.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="没找到该帖子"
            )
        
        return {"status": 200, "message": "帖子成功删除"}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"网络错误: {str(e)}"
        )

@router.post("/editpost/")
async def editpost(post_data: EditPostRequest, db: cursor.MySQLCursor = Depends(get_db)):
    try:
        query = "UPDATE post SET title = %s, content = %s, created_at = %s, tag = %s WHERE id = %s"
        db.execute(query, (post_data.title, post_data.content, post_data.created_at, post_data.tag, post_data.id))
        db.execute("COMMIT")
        
        if db.rowcount == 0:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="没找到该帖子"
            )
        
        return {"status": 200, "message": "帖子修改成功"}
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"网络错误: {str(e)}"
        )

# @router.get("/users/{user_id}")
# async def get_user(user_id: int,db: cursor.MySQLCursor = Depends(get_db)):
#     query = "SELECT * FROM users WHERE id = %s"
#     db.execute(query, (user_id,))
#     result = db.fetchall()
#     if result:
#         return {"user_id": result[0][0], "username": result[0][1]}
#     else:
#         return {"error": "User not found"}
    
# @router.get("/user_name/{user_name}")
# async def insert_user(user_name: str,
#                       db: cursor.MySQLCursor = Depends(get_db)):
#     query = "INSERT INTO users (name) VALUES (%s)"
#     db.execute(query, (user_name,))
#     result = db.fetchone()
#     db.execute("COMMIT")
#     return {"user_name": user_name}

# @router.get("/get_token")
# async def get_token(token):
#     data= get_user_token(token)
#     return data
