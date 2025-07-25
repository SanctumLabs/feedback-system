from app.domain.ports.outbound import QuestionWriteRepositoryPort
from app.domain.entities import QuestionEntity
from app.repositories.mappers import (
    map_question_entity_to_model,
    map_question_model_to_entity,
)
from app.infra.database import DatabaseClientDep
from app.infra.logger import logger
from app.infra.logger import logger, log_function_call


class QuestionWriteRepositoryAdapter(QuestionWriteRepositoryPort):
    """
    Question write repository adapter handles the write operations for writing question data
    """

    def __init__(self, db_client: DatabaseClientDep):
        self.db_client = db_client
        self.session = self.db_client.session

    @log_function_call()
    async def add(self, entity: QuestionEntity):
        try:
            with self.session() as session:
                question = map_question_entity_to_model(entity)
                session.add(question)
                session.refresh(question)
                session.commit()
                return map_question_model_to_entity(question)
        except Exception as exc:
            logger.error(f"Failed to persist sms {entity}. {exc}")
            raise exc

    def remove(self, entity):
        raise NotImplementedError

    def update(self, entity):
        raise NotImplementedError


QuestionWriteRepositoryAdapter


def question_write_repository_dep(
    db_client: DatabaseClientDep,
) -> QuestionWriteRepositoryPort:
    return QuestionWriteRepositoryAdapter(db_client)
