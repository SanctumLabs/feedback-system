from app.domain.ports.outbound import QuestionReadRepositoryPort
from app.infra.database import DatabaseClientDep
from app.infra.logger import logger, log_function_call


class QuestionReadRepositoryAdapter(QuestionReadRepositoryPort):
    """
    Question read repository adapter handles the reading operations for retrieving questions
    """

    def __init__(self, db_client: DatabaseClientDep):
        self.db_client = db_client
        self.session = db_client.session

    @log_function_call()
    def get_by_id(self, id):
        raise NotImplementedError

    @log_function_call()
    def get_all(self):
        raise NotImplementedError


def question_read_repository_dep(
    db_client: DatabaseClientDep,
) -> QuestionReadRepositoryPort:
    return QuestionReadRepositoryAdapter(db_client)
