import asyncio
from logging.config import fileConfig

from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy.ext.asyncio import AsyncEngine
from sqlalchemy import pool
from sqlmodel import SQLModel
from alembic import context
from src.auth.models import User
 # adjust path as needed

# this is the Alembic Config object, which provides access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# Import your models here if needed
# from your_app import models
# target_metadata = models.Base.metadata
target_metadata = SQLModel.metadata


# Fetch and validate the SQLAlchemy URL
url = config.get_main_option("sqlalchemy.url")
print("🔍 SQLAlchemy URL from alembic.ini:", url)

if not url.startswith("postgresql+asyncpg://"):
    raise RuntimeError("❌ Your sqlalchemy.url must use the asyncpg driver (postgresql+asyncpg://). Found: " + url)

# Create the async engine
connectable: AsyncEngine = create_async_engine(
    url,
    poolclass=pool.NullPool,
    connect_args={"server_settings": {"jit": "off"}},
)


async def run_migrations_online():
    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)


def do_run_migrations(connection):
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        #literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def run_async_migrations():
    asyncio.run(run_migrations_online())


# Main entry point
if context.is_offline_mode():
    raise RuntimeError("❌ Offline mode is not supported with async migrations.")
else:
    run_async_migrations()
