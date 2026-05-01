from sqlalchemy.orm import Session
from ..models import User
from ..core.auth import hash_password

def create_user(db: Session, email, password):
    existing_user = get_user_by_email(db, email)
    if existing_user:
        return None   
    user = User(email=email, password=hash_password(password))
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def get_user_by_email(db, email):
    return db.query(User).filter(User.email == email).first()