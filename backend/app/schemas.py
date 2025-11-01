from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: int
    email: EmailStr
    class Config:
        orm_mode = True

class PasswordCreate(BaseModel):
    username: str
    password: str
    site: str
    site_user: str
    site_pass: str

class PasswordOut(BaseModel):
    id: int
    site: str
    username: str
    class Config:
        orm_mode = True

