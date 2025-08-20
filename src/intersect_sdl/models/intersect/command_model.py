from pydantic import BaseModel


class Command(BaseModel):
    program: str
    recipe: str
