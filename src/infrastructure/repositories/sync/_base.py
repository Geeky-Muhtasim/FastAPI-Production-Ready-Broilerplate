
from typing import Generic, TypeVar, Type
from sqlalchemy.orm import Session

T = TypeVar("T")

class CrudRepository(Generic[T]):
    orm_model: Type[T]

    def __init__(self, session: Session):
        self.session = session

    def add(self, obj: T) -> T:
        self.session.add(obj)
        self.session.flush()
        self.session.refresh(obj)
        return obj
