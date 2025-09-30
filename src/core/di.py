
# Simple DI provider switching between sync and async adapters.
from core.config import settings
from infrastructure.db.sync_session import SessionLocal as SyncSessionLocal
from infrastructure.repositories.sync.users import SyncUserRepository
from infrastructure.repositories.sync.todos import SyncTodoRepository
from infrastructure.uow.sync_uow import SyncUnitOfWork

# Async prototypes (ready for extension)
from infrastructure.db.async_session import AsyncSessionLocal  # noqa: F401
from infrastructure.repositories.asyncio.users import AsyncUserRepository  # noqa: F401
from infrastructure.repositories.asyncio.todos import AsyncTodoRepository  # noqa: F401
from infrastructure.uow.async_uow import AsyncUnitOfWork  # noqa: F401

def get_uow():
    if settings.DB_ASYNC:
        # Wire the async UoW here if you enable full async path end-to-end.
        # For now keep sync as production default (robust + simpler).
        # return AsyncUnitOfWork(AsyncSessionLocal)
        return SyncUnitOfWork(SyncSessionLocal)
    return SyncUnitOfWork(SyncSessionLocal)

def get_repositories(session):
    if settings.DB_ASYNC:
        # return AsyncUserRepository(session), AsyncTodoRepository(session)
        return SyncUserRepository(session), SyncTodoRepository(session)
    return SyncUserRepository(session), SyncTodoRepository(session)
