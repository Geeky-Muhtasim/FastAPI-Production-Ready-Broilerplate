
from dataclasses import dataclass
from typing import Optional

@dataclass(slots=True)
class Todo:
    id: Optional[int]
    owner_id: int
    title: str
    completed: bool = False
