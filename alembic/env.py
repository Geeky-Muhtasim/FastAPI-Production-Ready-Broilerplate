
from logging.config import fileConfig
from sqlalchemy import engine_from_config, pool
from alembic import context
import os, sys
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), "src")))

from core.config import settings  # type: ignore
from infrastructure.models.base import Base  # type: ignore
from infrastructure.models.user import UserORM  # noqa
from infrastructure.models.todo import TodoORM  # noqa

config = context.config
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

def get_url():
    return settings.SYNC_DATABASE_URI

def run_migrations_offline():
    url = get_url()
    context.configure(
        url=url,
        target_metadata=Base.metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    connectable = engine_from_config(
        {"sqlalchemy.url": get_url()},
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=Base.metadata)
        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
