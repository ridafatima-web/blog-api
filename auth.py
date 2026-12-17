from jose import jwt,JWTError
from datetime import datetime,timedelta,timezone
from fastapi import HTTPException,Depends
from fastapi.security import OAuth2PasswordBearer
import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY= os.getenv("SECRET_KEY")
ALGORITH= os.getenv("ALGORITH")
ACCESS_TOKEN_EXPIRE_MINUTES= "30"

oauth_2schema = OAuth2PasswordBearer(tokenUrl="login")

#token create
def create_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc)+ timedelta(minutes=int(ACCESS_TOKEN_EXPIRE_MINUTES))

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITH)

def verify_token(token: str = Depends(oauth_2schema)):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms=ALGORITH)
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid Token")
