from pydantic import BaseModel, EmailStr

class Token(BaseModel):
  access_token: str
  token_type: str = "bearer"

class UserBase(BaseModel):
  email: EmailStr

class LoginRequest(UserBase):
  password: str
