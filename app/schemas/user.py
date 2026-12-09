from pydantic import BaseModel


class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str
    
    
from pydantic import BaseModel


# Schema for user registration
class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str


# Schema for user login
class UserLogin(BaseModel):
    email: str
    password: str
