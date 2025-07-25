from typing import Optional, Sequence
from sanctumlabs_dbkit.sql.callbacks import on_commit
from app.core.repository import Callback
from app.domain.ports.outbound import SurveyReadRepositoryPort
from app.infra.database import DatabaseClientDep
from app.infra.logger import logger
from app.domain.entities import SurveyEntity
from app.repositories.models import Survey
from app.repositories.mappers import (
    map_survey_model_to_entity,
)
from app.infra.logger import logger, log_function_call


class SurveyReadRepositoryAdapter(SurveyReadRepositoryPort):
    """
    Survey read repository adapter handles the reading operations for retrieving survey
    """

    def __init__(self, db_client: DatabaseClientDep):
        self.db_client = db_client
        self.session = db_client.session

    @log_function_call()
    async def get_by_id(
        self, id: str, callback: Optional[Callback]
    ) -> Optional[SurveyEntity]:
        if callback:
            logger.info(f"Setting up callback for retrieving survey by id {id}")
            on_commit(self.session, callback)

        try:
            logger.info(f"Retrieving survey by id {id}")
            with self.session as session:
                survey_model = session.query(Survey).filter_by(identifier=id).first()
                if not survey_model:
                    logger.warning(f"Survey {id} not found")
                    return None
                return map_survey_model_to_entity(survey_model)
        except Exception as exc:
            logger.error(f"Failed to retrieve survey by id {id}. {exc}")
            raise exc

    @log_function_call()
    async def get_all(
        self, callback: Optional[Callback] = None
    ) -> Sequence[SurveyEntity]:
        if callback:
            logger.info("Setting up callback for retrieving all surveys")
            on_commit(self.session, callback)

        try:
            logger.info("Retrieving surveys")
            with self.session as session:
                survey_models = session.query(Survey).all()
                return list(map(map_survey_model_to_entity, survey_models))
        except Exception as exc:
            logger.error(f"Failed to retrieve surveys. {exc}")
            raise exc


def survey_read_repository_dep(
    db_client: DatabaseClientDep,
) -> SurveyReadRepositoryPort:
    return SurveyReadRepositoryAdapter(db_client)
