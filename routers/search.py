from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

import models
from database import get_db
from schemas import UserOut

router = APIRouter()


@router.get("/search", response_model=UserOut)
def search_user(username: str, db: Session = Depends(get_db)):
    existing_user = db.query(models.User).filter(models.User.username == username).first()
    if existing_user:
        return existing_user

    raise HTTPException(status_code=404, detail="User not found")
