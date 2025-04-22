from typing import Annotated, Optional

from fastapi import Depends
from sanctumlabs_dbkit.sql.repository import Repository as DAO
from sanctumlabs_dbkit.sql.session import Session

from app.infra.database import DBSessionDep
from app.repositories.models import Response


class ResponseDAO(DAO[Response]):
    def __init__(self, session: Session):
        super().__init__(model=Response, session=session)

    def find_by_identifier(self, identifier: str) -> Optional[Response]:
        statement = self.query().where(Response.identifier == identifier).limit(1)

        return self.session.scalars(statement).first()


def response_dao_dep(session: DBSessionDep) -> ResponseDAO:
    return ResponseDAO(session)


ResponseDAODep = Annotated[ResponseDAO, Depends(response_dao_dep)]
