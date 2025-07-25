from app.domain.ports.outbound import ResponseReadRepositoryPort
from app.infra.database import DatabaseClientDep
from app.infra.logger import logger, log_function_call


class ResponseReadRepositoryAdapter(ResponseReadRepositoryPort):
    """
    Response read repository adapter handles the reading operations for retrieving responses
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


def response_read_repository_dep(
    db_client: DatabaseClientDep,
) -> ResponseReadRepositoryPort:
    return ResponseReadRepositoryAdapter(db_client)
