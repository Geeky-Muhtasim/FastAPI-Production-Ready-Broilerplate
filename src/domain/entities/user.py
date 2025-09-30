
from dataclasses import dataclass
from typing import Optional

@dataclass(slots=True)
class User:
    id: Optional[int]
    email: str
    full_name: Optional[str]
    is_active: bool = True
