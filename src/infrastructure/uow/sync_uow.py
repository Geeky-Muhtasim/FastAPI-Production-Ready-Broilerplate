
from sqlalchemy.orm import Session
from domain.ports.uow import IUnitOfWork

class SyncUnitOfWork(IUnitOfWork):
    def __init__(self, session_factory):
        self._session_factory = session_factory
        self._session: Session | None = None

    def __enter__(self):
        self._session = self._session_factory()
        return self

    def __exit__(self, exc_type, exc, tb):
        try:
            if exc_type:
                self._session.rollback()
            else:
                self._session.commit()
        finally:
            self._session.close()

    def commit(self):
        self._session.commit()

    def rollback(self):
        self._session.rollback()

    @property
    def session(self):
        return self._session
