
from pydantic import BaseModel
from domain.entities.todo import Todo
from domain.ports.todo_repo import ITodoRepository
from domain.ports.uow import IUnitOfWork

class CreateTodoInput(BaseModel):
    owner_id: int
    title: str

class CreateTodoUC:
    def __init__(self, uow: IUnitOfWork, repo: ITodoRepository):
        self.uow = uow
        self.repo = repo

    def execute(self, args: CreateTodoInput) -> Todo:
        with self.uow:
            todo = Todo(id=None, owner_id=args.owner_id, title=args.title, completed=False)
            created = self.repo.create(todo)
            self.uow.commit()
            return created

class ListTodosUC:
    def __init__(self, uow: IUnitOfWork, repo: ITodoRepository):
        self.uow = uow
        self.repo = repo

    def execute(self, owner_id: int) -> list[Todo]:
        with self.uow:
            return self.repo.list_by_owner(owner_id)
