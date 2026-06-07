from pydantic import BaseModel


class LoginData(BaseModel):
    username: str
    password: str


class UserOut(BaseModel):
    username: str

    model_config = {"from_attributes": True}
