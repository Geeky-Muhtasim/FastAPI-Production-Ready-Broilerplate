
# Async UoW prototype for future extension.
class AsyncUnitOfWork:
    def __init__(self, session_factory):
        self._session_factory = session_factory
        self._session = None
    async def __aenter__(self):
        self._session = await self._session_factory()
        return self
    async def __aexit__(self, exc_type, exc, tb):
        pass
    def commit(self): ...
    def rollback(self): ...
    @property
    def session(self): return self._session
