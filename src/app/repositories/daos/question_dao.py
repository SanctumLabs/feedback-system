from typing import Annotated, Optional

from fastapi import Depends
from sanctumlabs_dbkit.sql.repository import Repository as DAO
from sanctumlabs_dbkit.sql.session import Session

from app.infra.database import DBSessionDep
from app.repositories.models import Question


class QuestionDAO(DAO[Question]):
    def __init__(self, session: Session):
        super().__init__(model=Question, session=session)

    def find_by_identifier(self, identifier: str) -> Optional[Question]:
        statement = self.query().where(Question.identifier == identifier).limit(1)

        return self.session.scalars(statement).first()


def question_dao_dep(session: DBSessionDep) -> QuestionDAO:
    return QuestionDAO(session)


QuestionDAODep = Annotated[QuestionDAO, Depends(question_dao_dep)]
