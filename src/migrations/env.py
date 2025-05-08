import re
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool, text
from alembic import context
from alembic.script import write_hooks
from app.settings import DatabaseSettings
from migrations.initialize_db import create_database_with_schema_if_not_exists


# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config
db_settings = DatabaseSettings()
target_schema = db_settings.db_schema

# Interpret the config file for Python logging.
# This line sets up loggers basically.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# add your model's MetaData object here
# for 'autogenerate' support
# from myapp import mymodel
# target_metadata = mymodel.Base.metadata
# from app.repositories.models.base import Base
from sanctumlabs_dbkit.sql.models import BaseModel as Base

target_metadata = Base.metadata

# other values from the config, defined by the needs of env.py,
# can be acquired:
# my_important_option = config.get_main_option("my_important_option")
config.set_main_option("alembic_version", target_schema)
# ... etc.


def get_url():
    database_url = context.get_x_argument(as_dictionary=True).get("database_url")
    return database_url or db_settings.database_url


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        include_schemas=True,        
        version_table_schema=target_schema
    )

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    configuration = config.get_section(config.config_ini_section)
    configuration["sqlalchemy.url"] = get_url()
    connectable = engine_from_config(
        configuration,
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )
    
    create_database_with_schema_if_not_exists(connectable, target_schema)
    
    with connectable.connect() as connection:
        # FIXME: this is a workaround for alembic to use the correct schema, but seems to not work correctly, investigation on this needs to be done
        # connection.execute(text(f"SET search_path TO {target_schema}"))
        connection.execute(text(f"CREATE SCHEMA IF NOT EXISTS {target_schema}"))
        connection.commit()

        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=False,
            include_schemas=True,
            version_table_schema=target_schema,
        )

        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()


@write_hooks.register("audit_log")
def add_audit_log(filename, options):
    create_table = re.compile("op\\.create_table\\('([^']+)'")

    lines = []
    is_downgrade = False
    tables = []

    with open(filename) as f:
        for line in f:
            if "def downgrade" in line:
                is_downgrade = True

            if not is_downgrade:
                match = create_table.search(line)

                if match:
                    current_table = match.groups()[0]

                    tables.append(current_table)

                if "### end Alembic commands" in line:
                    if tables:
                        lines.append("    from sqlalchemy import text\n")
                        lines.append("    from sqlalchemy.orm import sessionmaker\n")
                        lines.append("    Session = sessionmaker()  # noqa: N806\n")
                        lines.append("    bind = op.get_bind()\n")
                        lines.append("    session = Session(bind=bind)\n")
                        for table in tables:
                            lines.append(
                                f"    session.execute(text(\"SELECT audit.audit_table('{table}')\"))\n"
                            )

            lines.append(line)

    with open(filename, "w") as f:
        f.writelines(lines)
