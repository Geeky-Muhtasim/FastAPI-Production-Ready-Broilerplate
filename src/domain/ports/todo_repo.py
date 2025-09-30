
from typing import Protocol, Iterable
from domain.entities.todo import Todo

class ITodoRepository(Protocol):
    def list_by_owner(self, owner_id: int) -> list[Todo]: ...
    def create(self, todo: Todo) -> Todo: ...
