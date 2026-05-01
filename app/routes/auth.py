from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..db.database import SessionLocal
from ..schemas import UserCreate, UserLogin
from ..schemas import APIResponse
from ..crud import user as user_crud
from ..core import auth

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/register",response_model=APIResponse)
def register(user: UserCreate, db: Session = Depends(get_db)):
    db_user = user_crud.create_user(db, user.email, user.password)
    if db_user is None:
        return {
            "success": False,
            "message": "User already exists",
            "data": None
        }

    #  Success case
    return {
        "success": True,
        "message": "User registered successfully",
        "data": {
            "id": db_user.id,
            "email": db_user.email
        }
    }
    
@router.post("/login", response_model=APIResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):

    db_user = user_crud.get_user_by_email(db, user.email)

    #  Invalid credentials
    if not db_user or not auth.verify_password(user.password, db_user.password):
        return {
            "success": False,
            "message": "Invalid email or password",
            "data": None
        }

    #  Generate token
    token = auth.create_token({"user_id": db_user.id})

    return {
        "success": True,
        "message": "Login successful",
        "data": {
            "access_token": token,
            "token_type": "bearer"
        }
    }