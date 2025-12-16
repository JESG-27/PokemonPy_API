from pydantic import BaseModel

class Pokemon(BaseModel):
    name: str
    height: int
    weight: int
    base_experience: int