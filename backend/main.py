from typing import Annotated, Union,List
from fastapi import Body, FastAPI,Query,Path,Form,File,UploadFile,HTTPException
from fastapi.middleware.cors import CORSMiddleware  # 解决跨域
from pydantic import BaseModel
from enum import Enum
from datetime import datetime
from fastapi.encoders import jsonable_encoder
from routers.db_router import router as db_router

app=FastAPI(title="Todo List API",version="1.0")

origins=[
   "http://localhost:5173"
]

app.add_middleware(
   CORSMiddleware,
   allow_origins=origins,
   allow_credentials=True,
   allow_methods=["*"],
   allow_headers=["*"],
)

@app.get("/todo/{title}")
async def get_todo(title:str|None = None):
     return {'title':title}

app.include_router(db_router)
