from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import get_db
from schemas import LoginData
from security import create_access_token, get_hashed_password

router = APIRouter()


@router.post("/users", status_code=201)
def users(data: LoginData, db: Session = Depends(get_db)):
    existing_user = (
        db.query(models.User)
        .filter(models.User.username == data.username)
        .first())

    if existing_user:
        raise HTTPException(status_code=409, detail="User already exists")

    user = models.User(
        username=data.username,
        password=get_hashed_password(data.password),
    )

    db.add(user)
    db.commit()
    db.refresh(user)

    return {
        "access_token": create_access_token(user.username),
        "token_type": "bearer",
        "username": data.username,
        "message": "success"
    }
