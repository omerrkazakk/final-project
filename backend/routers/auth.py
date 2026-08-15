from fastapi import APIRouter, Depends, HTTPException
from schemas.user import UserCreate, UserResponse, UserLogin
from models.user import User
from database import get_db
from sqlalchemy.orm import Session
from core.security import hash_password, verify_password
from core.jwt import create_access_token
from core.dependencies import get_current_user

router = APIRouter(prefix="/auth")

@router.get("/test")
def test():
    return {"message": "auth çalışıyor"}

@router.post("/register", response_model=UserResponse)
def register(
    user_data: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Bu email zaten kayıtlı"
        )

    new_user = User(
        name=user_data.name,
        email=user_data.email,
        password_hash=hash_password(user_data.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user

@router.post("/login")
def login(
    user_data: UserLogin,
    db: Session = Depends(get_db)
):

    person = db.query(User).filter(
        User.email == user_data.email
    ).first()
    if not person:
        raise HTTPException(
            status_code=404,
            detail="Kullanıcı Bulunamadı"
        )
    if not verify_password(
        user_data.password,
        person.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Şifre Yanlış"
        )
    token = create_access_token(
        {
            "sub": str(person.id)
        }
    )
    return {
        "access_token": token,
        "token_type": "bearer"
    }

@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user