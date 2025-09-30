
from typing import Optional
from sqlalchemy import select
from sqlalchemy.orm import Session
from domain.entities.user import User
from domain.ports.user_repo import IUserRepository
from infrastructure.models.user import UserORM
from ._base import CrudRepository

class SyncUserRepository(CrudRepository[UserORM], IUserRepository):
    orm_model = UserORM

    def __init__(self, session: Session):
        super().__init__(session)

    def _to_entity(self, row: UserORM) -> User:
        return User(id=row.id, email=row.email, full_name=row.full_name, is_active=row.is_active)

    def get_by_email(self, email: str) -> Optional[User]:
        row = self.session.execute(select(UserORM).where(UserORM.email == email)).scalar_one_or_none()
        return self._to_entity(row) if row else None

    def create(self, user: User, password_hash: str) -> User:
        row = UserORM(email=user.email, full_name=user.full_name, hashed_password=password_hash, is_active=True)
        created = self.add(row)
        return self._to_entity(created)
