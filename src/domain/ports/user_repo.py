
from typing import Protocol, Optional, Iterable
from domain.entities.user import User

class IUserRepository(Protocol):
    def get_by_email(self, email: str) -> Optional[User]: ...
    def create(self, user: User, password_hash: str) -> User: ...
