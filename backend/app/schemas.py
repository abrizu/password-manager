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
    site: str
    username: str
    password: str  # plaintext from frontend

class PasswordOut(BaseModel):
    id: int
    site: str
    username: str
    class Config:
        orm_mode = True

