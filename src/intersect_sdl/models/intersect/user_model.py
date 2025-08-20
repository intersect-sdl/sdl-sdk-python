from pydantic import BaseModel


class UserModel(BaseModel):
    username: str
    email: str
    is_active: bool = True
