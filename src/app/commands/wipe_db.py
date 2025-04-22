from sqlalchemy import text
from sanctumlabs_dbkit.sql import SessionLocal

if __name__ == "__main__":
    with SessionLocal.begin() as session:
        session.execute(text("DROP SCHEMA IF EXISTS feedback CASCADE"))
        session.execute(text("DROP SCHEMA IF EXISTS audit CASCADE"))
        session.execute(text("CREATE SCHEMA feedback"))
