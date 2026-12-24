from pydantic import BaseModel
class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    email = Column(String, unique=True, index=True)
    password : str

class UserResponse(BaseModel):
    id: int
    username : str
    email = Column(String, unique=True, index=True)
    role : str
    is_active: bool