from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from jose import jwt
from database import get_db
from models.user import User

oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="/auth/login"
)
SECRET_KEY = "SECRET_KEY"
ALGORITHM = "HS256"

def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        user_id = payload.get("sub")
        if user_id is None:
            raise HTTPException(
                status_code=401,
                detail="Geçersiz token"
            )
    except:
        raise HTTPException(
            status_code=401,
            detail="Token doğrulanamadı"
        )
    user = db.query(User).filter(
        User.id == int(user_id)
    ).first()
    if user is None:
        raise HTTPException(
            status_code=404,
            detail="Kullanıcı bulunamadı"
        )
    return user