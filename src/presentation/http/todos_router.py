
from fastapi import APIRouter, Depends
from infrastructure.db.sync_session import SessionLocal
from core.di import get_uow, get_repositories
from domain.use_cases.todos import CreateTodoUC, ListTodosUC, CreateTodoInput
from presentation.http.todos_schemas import TodoCreate, TodoOut
from typing import List
from auth.deps import get_current_subject

router = APIRouter()

def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=TodoOut, status_code=201)
def create_todo(payload: TodoCreate, subject: str = Depends(get_current_subject), session = Depends(get_session)):
    uow = get_uow()
    _, todo_repo = get_repositories(session)
    uc = CreateTodoUC(uow=uow, repo=todo_repo)
    todo = uc.execute(CreateTodoInput(owner_id=int(subject), title=payload.title))
    return todo

@router.get("/", response_model=List[TodoOut])
def list_todos(subject: str = Depends(get_current_subject), session = Depends(get_session)):
    uow = get_uow()
    _, todo_repo = get_repositories(session)
    uc = ListTodosUC(uow=uow, repo=todo_repo)
    return uc.execute(owner_id=int(subject))
