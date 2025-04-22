"""
Contains functions that are used in the initialization of the database when performing migrations
"""
from sqlalchemy import Engine, inspect, text
from sqlalchemy_utils import create_database, database_exists

def create_database_with_schema_if_not_exists(engine: Engine, schema_name: str) -> None:
    """Creates the database with a given schema if it doesn't exist

    Args:
        engine (Engine): The database engine
        schema_name (str): the schema to create
    """
    
    # Create database if it doesn't exist
    if not database_exists(engine.url):
        print(f"Creating database {engine.url}")
        create_database(engine.url)
    
    # Check if schema exists using inspect
    inspector = inspect(engine)
    schemas = inspector.get_schema_names()

    # Create schema if it doesn't exist
    if schema_name not in schemas:
        print(f"Creating schema {schema_name}")
        with engine.begin() as conn:
            conn.execute(text(f"CREATE SCHEMA IF NOT EXISTS {schema_name}"))
            conn.commit()
