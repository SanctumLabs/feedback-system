from typing import Optional
from sanctumlabs_dbkit.sql.callbacks import on_commit

from app.core.repository import Callback
from app.domain.ports.outbound import ResponseWriteRepositoryPort
from app.infra.database import DatabaseClientDep
from app.infra.logger import logger
from app.domain.entities import ResponseEntity
from app.repositories.mappers import (
    map_response_entity_to_model,
    map_response_model_to_entity,
)
from app.infra.logger import logger, log_function_call


class ResponseWriteRepositoryAdapter(ResponseWriteRepositoryPort):
    """
    Response write repository adapter handles the writing operations for responses
    """

    def __init__(self, db_client: DatabaseClientDep):
        self.db_client = db_client
        self.session = db_client.session

    # @log_function_call()
    async def add(
        self, entity: ResponseEntity, callback: Optional[Callback] = None
    ) -> ResponseEntity:
        if callback:
            logger.info("Setting up callback for creating new survey")
            on_commit(self.session, callback)

        try:
            logger.info(f"Saving new survey response {entity}")
            with self.session as session:
                survey_response_model = map_response_entity_to_model(entity)
                session.add(survey_response_model)
                session.commit()
                session.refresh(survey_response_model)
                return map_response_model_to_entity(survey_response_model)
        except Exception as exc:
            logger.error(
                f"Failed to persist survey response {entity} with exception {exc}"
            )
            raise exc

    @log_function_call()
    async def remove(self, entity, callback: Optional[Callback] = None):
        raise NotImplementedError

    @log_function_call()
    async def update(self, entity, callback: Optional[Callback] = None):
        raise NotImplementedError


def response_write_repository_dep(
    db_client: DatabaseClientDep,
) -> ResponseWriteRepositoryPort:
    return ResponseWriteRepositoryAdapter(db_client)
