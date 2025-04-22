from typing import Annotated, Optional

from fastapi import Depends
from sanctumlabs_dbkit.sql.repository import Repository as DAO
from sanctumlabs_dbkit.sql.session import Session

from app.infra.database import DBSessionDep
from app.repositories.models import Survey


class SurveyDAO(DAO[Survey]):
    def __init__(self, session: Session):
        super().__init__(model=Survey, session=session)

    def find_by_identifier(self, identifier: str) -> Optional[Survey]:
        statement = self.query().where(Survey.identifier == identifier).limit(1)

        return self.session.scalars(statement).first()


def survey_dao_dep(session: DBSessionDep) -> SurveyDAO:
    return SurveyDAO(session)


SurveyDAODep = Annotated[SurveyDAO, Depends(survey_dao_dep)]
