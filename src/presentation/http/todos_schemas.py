
from pydantic import BaseModel

class TodoCreate(BaseModel):
    title: str

class TodoOut(BaseModel):
    id: int
    owner_id: int
    title: str
    completed: bool
    model_config = {"from_attributes": True}
