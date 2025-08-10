import jwt
from datetime import datetime,timedelta,timezone
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer

SECRET_KEY="1658c28e3c7fbe75a25fcdb737cb63a0b371197220f263c6ac887ab7c0cf5c63"
ALGORITHM="HS256"
ACCESS_TOKEN_EXPIRE_MINUTES=300

oauth_schema = OAuth2PasswordBearer(tokenUrl="/Login/")


def create_user_token(data:dict):
  to_encode=data.copy()
  to_encode.update({"exp":datetime.now(timezone.utc)+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)})#设置过期时间
  encode_jwt=jwt.encode(
    to_encode,
    SECRET_KEY,
    algorithm=ALGORITHM
  )
  return encode_jwt

def get_user_token(token:str = Depends(oauth_schema)):
  try:
    payload = jwt.decode(
      token,
      SECRET_KEY,
      algorithms=[ALGORITHM]
    )
    return payload
  except jwt.ExpiredSignatureError:
    raise HTTPException(
      status_code=status.HTTP_401_UNAUTHORIZED,
      detail="Token has expired"
    )
    