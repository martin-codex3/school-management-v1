import asyncio
from logging.config import fileConfig

from alembic import context
from sqlalchemy import pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import async_engine_from_config

from app.config.settings.app_settings import AppSettings
from app.models.academic_terms.academic_term import AcademicTerm  # noqa: F401
from app.models.academic_years.academic_years import AcademicYear  # noqa: F401
from app.models.application_user.application_user import ApplicationUser  # noqa: F401
from app.models.calendar_events.calendar_event import CalendarEvent  # noqa: F401
from app.models.departments.department_model import Department  # noqa: F401
from app.models.educational_levels.educational_level import EducationalLevel  # noqa: F401
from app.models.grade_levels.grade_level import GradeLevel  # noqa: F401
from app.models.roles.role import Role  # noqa: F401
from app.models.tenant.tenant import Tenant  # noqa: F401
from app.models.tenant_user.tenant_user import TenantUser  # noqa: F401
from app.models.user_roles.user_role import UserRole  # noqa: F401
from app.utils.base import Base

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.

database_url = AppSettings.database_url.render_as_string(hide_password=False)
config = context.config
config.set_main_option("sqlalchemy.url", database_url.replace("%", "%%"))

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
# ... etc.


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """In this scenario we need to create an Engine
    and associate a connection with the context.

    """

    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section, {}),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""

    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
