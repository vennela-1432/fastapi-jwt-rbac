# routes/auth.py
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from lib.database import get_session
from lib.models import User, UserCreate, Token, UserLogin
from utils.security import hash_password, verify_password, create_access_token

router = APIRouter()

@router.post("/register", response_model=User)
def register(user: UserCreate, session: Session = Depends(get_session)):
    existing_user = session.exec(select(User).where(User.username == user.username)).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Username already exists")
    
    user.password = hash_password(user.password)
    new_user = User(**user.dict())
    session.add(new_user)
    session.commit()
    session.refresh(new_user)
    return new_user

@router.post("/login", response_model=Token)
def login(user: UserLogin, session: Session = Depends(get_session)):
    db_user = session.exec(select(User).where(User.username == user.username)).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token_data = {"sub": db_user.username, "role": db_user.role}
    token = create_access_token(token_data)
    return {"access_token": token, "token_type": "bearer"}
