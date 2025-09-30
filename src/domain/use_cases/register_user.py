
from pydantic import BaseModel, EmailStr
from core.exceptions.errors import ConflictError
from domain.entities.user import User
from domain.ports.user_repo import IUserRepository
from domain.ports.uow import IUnitOfWork
from auth.security import get_password_hash

class RegisterUserInput(BaseModel):
    email: EmailStr
    full_name: str | None = None
    password: str

class RegisterUserUC:
    def __init__(self, uow: IUnitOfWork, user_repo: IUserRepository):
        self.uow = uow
        self.user_repo = user_repo

    def execute(self, args: RegisterUserInput) -> User:
        with self.uow:
            existing = self.user_repo.get_by_email(args.email)
            if existing:
                raise ConflictError("Email already registered")
            user = User(id=None, email=args.email, full_name=args.full_name, is_active=True)
            created = self.user_repo.create(user, password_hash=get_password_hash(args.password))
            self.uow.commit()
            return created
