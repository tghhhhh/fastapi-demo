from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import get_db
from fastapi.security import OAuth2PasswordRequestForm
from security import create_access_token, verify_password

router = APIRouter()


@router.post("/login", status_code=200)
def login_user(data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.username == data.username).first()
    if not user or not verify_password(data.password, user.password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")

    token = create_access_token(user.username)

    return {
        "access_token": token,
        "token_type": "bearer",
        "username": user.username,
        "message": "success"
    }
