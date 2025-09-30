
from fastapi import APIRouter, Depends
from infrastructure.db.sync_session import SessionLocal
from core.di import get_uow, get_repositories
from domain.use_cases.register_user import RegisterUserUC, RegisterUserInput
from presentation.http.users_schemas import UserCreate, UserOut
from auth.security import create_access_token

router = APIRouter()

def get_session():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=UserOut, status_code=201)
def register_user(payload: UserCreate, session = Depends(get_session)):
    uow = get_uow()
    user_repo, _ = get_repositories(session)
    uc = RegisterUserUC(uow=uow, user_repo=user_repo)
    user = uc.execute(RegisterUserInput(**payload.model_dump()))
    return user

@router.post("/login")
def login(payload: UserCreate, session = Depends(get_session)):
    # Simple demo: register if not exists, then return token
    uow = get_uow()
    user_repo, _ = get_repositories(session)
    uc = RegisterUserUC(uow=uow, user_repo=user_repo)
    try:
        user = uc.execute(RegisterUserInput(**payload.model_dump()))
    except Exception:
        # Fall back: assume exists; fetch via repo
        user = user_repo.get_by_email(payload.email)
    token = create_access_token(str(user.id))
    return {"access_token": token, "token_type": "bearer"}
