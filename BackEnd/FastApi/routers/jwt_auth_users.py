from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timezone, timedelta

ALGORITHM = "HS256"
ACCESS_TOKEN_DURATION = 1
SECRET = "12ff32e8e6b83bf10eb6d07efbdd08563ef40cd4c6322dff471941be50f24938"

router = APIRouter()

oauth2 = OAuth2PasswordBearer(tokenUrl="login")

crypt = CryptContext(schemes=["bcrypt"])

#entidad Users
class User(BaseModel):
    username: str
    full_name: str
    email: str
    disabled: bool

class UserDB(User):
    password: str

users_db = {
        "vikesbal" : {
            "username": "vikesbal",
            "full_name": "victor espinoza",
            "email": "vhe.balboa@gmail.com",
            "disabled": False,
            "password" : "$2a$12$T1PLNkmlaE1bwHxCZ3KK/uZ0Jb0sUMUjywN1E4s9sauAJErHWlmrq"
        },
        "vikesbal2" : {
            "username": "vikesbal2",
            "full_name": "victor espinoza 2",
            "email": "vhe.balboa@gmail.com2",
            "disabled": True,
            "password" : "$2a$12$9X3ma7HMvRBLibtMFFq30.xjMJkvP..oQ/KzNv8ZyLaqO4bhG10A2"
        }
    }

def search_user_db(username: str):
    if username in users_db:
        return UserDB(**users_db[username])
    
def search_user(username: str):
    if username in users_db:
        return User(**users_db[username])
    
async def auth_user(token: str = Depends(oauth2)):
    try:
        username = jwt.decode(token, SECRET, algorithms=[ALGORITHM]).get("sub")
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "Credenciales de autenticacion invalidas", headers={"www-Autenticade":"Bearer"})
    except JWTError: 
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail = "Credenciales de autenticacion invalidas", headers={"www-Autenticade":"Bearer"})
    
    return search_user(username)

async def current_user(user: User = Depends(auth_user)):     
    if user.disabled:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "Usuario inactivo")
    
    return user
    
@router.post("/login")
async def login(form: OAuth2PasswordRequestForm= Depends()):
    user_db = users_db.get(form.username)
    if not user_db:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "El usuario no es correcto")

    user = search_user_db(form.username)

    if not crypt.verify(form.password, user.password):
         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail = "La contrasena no es correcta")
  
    access_token = {"sub": user.username, 
                    "exp": datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_DURATION)}

    return { "access_token": jwt.encode(access_token, SECRET, algorithm=ALGORITHM), "token_type":"bearer" }

@router.get("/users/me")
async def me(user: User = Depends(current_user)):
    return user