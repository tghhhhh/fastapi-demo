from fastapi import FastAPI

from database import Base, engine
from routers import delete, login, me, search, users

Base.metadata.create_all(bind=engine)
app = FastAPI()


app.include_router(users.router)
app.include_router(login.router)
app.include_router(search.router)
app.include_router(me.router)
app.include_router(delete.router)
