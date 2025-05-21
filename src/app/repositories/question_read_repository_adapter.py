from app.domain.ports.outbound import QuestionReadRepositoryPort
from app.infra.database import DatabaseClientDep


class QuestionReadRepositoryAdapter(QuestionReadRepositoryPort):
    """
    Question read repository adapter handles the reading operations for retrieving questions
    """

    def __init__(self, db_client: DatabaseClientDep):
        self.db_client = db_client
        self.session = db_client.session

    def get_by_id(self, id):
        raise NotImplementedError

    def get_all(self):
        raise NotImplementedError


def question_read_repository_dep(
    db_client: DatabaseClientDep,
) -> QuestionReadRepositoryPort:
    return QuestionReadRepositoryAdapter(db_client)
