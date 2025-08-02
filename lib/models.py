from sqlmodel import SQLModel, Field
from typing import Optional

# Database Models
class User(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    username: str = Field(index=True, unique=True)
    password: str
    role: str = Field(default="user")  # "admin" or "user"

class Project(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    description: str
    created_by: int = Field(foreign_key="user.id")

# Pydantic Models
class UserCreate(SQLModel):
    username: str
    password: str
    role: Optional[str] = "user"

class UserLogin(SQLModel):
    username: str
    password: str

class Token(SQLModel):
    access_token: str
    token_type: str = "bearer"

class ProjectCreate(SQLModel):
    name: str
    description: str

class ProjectRead(SQLModel):
    id: int
    name: str
    description: str
    created_by: int

    class Config:
        orm_mode = True

class ProjectUpdate(SQLModel):
    name: Optional[str] = None
    description: Optional[str] = None
