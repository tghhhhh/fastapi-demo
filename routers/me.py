from fastapi import APIRouter, Depends

from dependencies import get_current_user
from schemas import UserOut

router = APIRouter()


@router.get("/me", response_model=UserOut)
def get_me(current_user: UserOut = Depends(get_current_user)):
    return current_user
