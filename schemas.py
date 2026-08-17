from pydantic import BaseModel,EmailStr
# full name, email, password
class usersignup(BaseModel):
    full_name: str
    email: EmailStr
    password: str

class userlogin(BaseModel):
    email:EmailStr
    password:str

