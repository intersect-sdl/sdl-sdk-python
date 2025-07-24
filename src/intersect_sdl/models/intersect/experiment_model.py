from pydantic import BaseModel


class Experiment(BaseModel):
    program: str
    recipe: str
