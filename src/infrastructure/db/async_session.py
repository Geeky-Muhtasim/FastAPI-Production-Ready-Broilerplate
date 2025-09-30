
# Prototype for async. For full async, wire async engines and endpoints.
# Using sync URI purposely for simplicity; switch to async pg driver when needed.
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker
from core.config import settings

# Example DSN for async would be: postgresql+asyncpg://user:pass@host:5432/db
# engine = create_async_engine(settings.ASYNC_DATABASE_URI, pool_pre_ping=True)
# AsyncSessionLocal = async_sessionmaker(bind=engine, expire_on_commit=False)

# Placeholder to keep imports working if DB_ASYNC=true is set prematurely.
AsyncSessionLocal = None
