
from sqlalchemy import select
from sqlalchemy.orm import Session
from domain.entities.todo import Todo
from domain.ports.todo_repo import ITodoRepository
from infrastructure.models.todo import TodoORM
from ._base import CrudRepository

class SyncTodoRepository(CrudRepository[TodoORM], ITodoRepository):
    orm_model = TodoORM

    def __init__(self, session: Session):
        super().__init__(session)

    def _to_entity(self, row: TodoORM) -> Todo:
        return Todo(id=row.id, owner_id=row.owner_id, title=row.title, completed=row.completed)

    def list_by_owner(self, owner_id: int) -> list[Todo]:
        rows = self.session.execute(select(TodoORM).where(TodoORM.owner_id == owner_id)).scalars().all()
        return [self._to_entity(r) for r in rows]

    def create(self, todo: Todo) -> Todo:
        row = TodoORM(owner_id=todo.owner_id, title=todo.title, completed=todo.completed)
        created = self.add(row)
        return self._to_entity(created)
