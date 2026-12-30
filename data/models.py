from pydantic import BaseModel, EmailStr

class UserModel(BaseModel):
    id: int
    username: str
    email: EmailStr
    password: str