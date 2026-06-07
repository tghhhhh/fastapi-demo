from fastapi import HTTPException
from pwdlib import PasswordHash
from datetime import datetime, timedelta, timezone

import jwt

passwordHash = PasswordHash.recommended()

SECRET_KEY = "change-this-to-a-long-random-secret"
ALGORITHM = "HS256"
TOKEN_EXPIRE_MINUTES = 30

def get_hashed_password(password):
    return passwordHash.hash(password)

def verify_password(plain_password, hashed_password):
    return passwordHash.verify(plain_password, hashed_password)

def create_access_token(username):
    expire = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRE_MINUTES)
    payload = {
        "exp": expire,
        "sub": username,
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def decode_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if not username:
                raise HTTPException(status_code=401, detail="Invalid token")
        return username
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
