from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter(prefix="/users", 
                    tags=["users"],
                    responses={404: {"message" : "No encontrado"}})

#entidad Users
class User(BaseModel):
    id: int
    nombre: str
    apellido: str
    edad: int
    email: str
    
users_list = [User(id= 1, nombre = "Victor", apellido ="Espinoza", edad=40, email ="vhe.balboa@gmail.com"),
        User(id= 2, nombre = "Anghy", apellido ="Cruz", edad=42, email ="vhe.balboa1@gmail.com"),
        User(id= 3,nombre = "Tina", apellido = "Chambi", edad=45, email ="vhe.balboa2@gmail.com")]

@router.get("/usersjson")
async def usersjson():
    return [{"nombre" : "Victor", "apellido" : "Espinoza", "edad" : 40, "mail" : "vhe.balboa@gmail.com"},
            {"nombre" : "Anghy", "apellido" : "Cruz", "edad" : 42, "mail" : "vhe.balboa1@gmail.com"},
            {"nombre" : "Tina", "apellido" : "Chambi", "edad" : 45, "mail" : "vhe.balboa2@gmail.com"}
             ]

@router.get("/")
async def users():
    return  users_list

#Path
@router.get("/{id}")
async def user(id: int):
   return search_user(id)
    
#Query
@router.get("/user/")
async def user(id: int):
    return search_user(id)

@router.post("/",response_model=User ,status_code=201)
async def user(user: User):
    if type (search_user(user.id)) == User:
        raise HTTPException(status_code=404, detail="El usuario ya existe")
        #return { "error":"El usuario ya existe!" }
    else:
         users_list.append(user)
         return user 

@router.put("/")
async def user(user: User):
    found = False
    for index, saved_user in enumerate(users_list):
        if saved_user.id == user.id:
            users_list[index] = user
            found = True

    if not found:
        return { "error":"No se ha actualizado el usuario" }
    else:
        return user

@router.delete("/{id}")
async def user(id : int):
    found = False
    for index, saved_user in enumerate(users_list):
        if saved_user.id == id:
            del users_list[index]
            found = True
    if not found:
        return { "error":"No se ha eliminado el usuario" }  

def search_user(id: int):
    users = filter(lambda user: user.id == id , users_list)
    try:
        return  list(users)[0]
    except:
        return { "error":"No se ha encontrado el usuario" }
    


    