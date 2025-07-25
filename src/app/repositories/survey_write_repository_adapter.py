from typing import Optional
from sanctumlabs_dbkit.sql.callbacks import on_commit
from app.core.repository import Callback
from app.domain.ports.outbound import SurveyWriteRepositoryPort
from app.domain.requests import UpdateSurveyRequest
from app.infra.database import DatabaseClientDep
from app.domain.entities import SurveyEntity, QuestionEntity, QuestionOptionEntity
from app.repositories.mappers import (
    map_survey_entity_to_model,
    map_survey_model_to_entity,
    map_question_entity_to_model,
    map_question_option_entity_to_model,
)
from app.repositories.models import Survey, Question, QuestionOption
from app.infra.logger import logger
from app.domain.usecases.surveys.exceptions import SurveyNotFoundError
from app.infra.logger import logger, log_function_call


class SurveyWriteRepositoryAdapter(SurveyWriteRepositoryPort):
    """
    Survey write repository adapter handles the writing operations for surveys
    """

    def __init__(self, db_client: DatabaseClientDep):
        self.db_client = db_client
        self.session = self.db_client.session

    @log_function_call()
    async def add(
        self, entity: SurveyEntity, callback: Optional[Callback] = None
    ) -> SurveyEntity:
        if callback:
            logger.info("Setting up callback for creating new survey")
            on_commit(self.session, callback)

        try:
            logger.info(f"Saving new survey {entity}")
            with self.session as session:
                survey_model = map_survey_entity_to_model(entity)
                session.add(survey_model)
                session.refresh(survey_model)
                session.commit()
                return map_survey_model_to_entity(survey_model)
        except Exception as exc:
            logger.error(f"Failed to persist survey {entity}. {exc}")
            raise exc

    @log_function_call()
    async def remove(self, identifier: str, callback: Optional[Callback] = None):
        """
        Deletes a survey with a given ID from the repository.
        Args:
            identifier: The ID of the survey to delete.
            callback: Optional callback to be invoked after the deletion is committed.
        Raises:
            SurveyNotFoundError: If the survey with the given identifier is not found.
        """
        if callback:
            logger.info("Setting up callback for deleting a survey")
            on_commit(self.session, callback)
        try:
            logger.info(f"Deleting survey {identifier}")
            with self.session as session:
                survey_model = (
                    session.query(Survey).filter_by(identifier=identifier).first()
                )
                if not survey_model:
                    raise SurveyNotFoundError(identifier)
                session.delete(survey_model)
                session.commit()
        except Exception as exc:
            logger.error(f"Failed to delete survey {identifier} with exception {exc}")
            raise exc

    @log_function_call()
    async def update(
        self, request: UpdateSurveyRequest, callback: Optional[Callback] = None
    ) -> SurveyEntity:
        if callback:
            logger.info("Setting up callback for updating a survey")
            on_commit(self.session, callback)
        try:
            with self.session as session:
                survey_identifier = request.identifier

                logger.info(f"Updating survey {survey_identifier}")
                survey_model = (
                    session.query(Survey)
                    .filter_by(identifier=survey_identifier)
                    .first()
                )
                if not survey_model:
                    raise SurveyNotFoundError(survey_identifier)

                # We update fields of the survey that are not none, else we leave the fields as was before
                survey_model.title = (
                    request.title if request.title else survey_model.title
                )
                survey_model.status = (
                    request.status if request.status else survey_model.status
                )
                survey_model.survey_type = (
                    request.survey_type
                    if request.survey_type
                    else survey_model.survey_type
                )

                # perform updates on the questions
                survey_question_requests = request.questions

                # TODO: potential area to improve and run these in parallel to avoid issues of slow processing when handling large update queries
                # now an update may need to be made for the questions and their question options
                if len(survey_question_requests) > 0:
                    logger.info(
                        f"Updating {len(survey_question_requests)} question{'s' if len(survey_question_requests) > 1 else ''} on survey {survey_identifier}"
                    )

                    # update the questions and their options if any updates need to be made. Note that this will run sequentially and WILL NOT exit the loop in case
                    # there are failures in updating a question or creating a new one, this is to prevent failures in bulk updates from stopping the process
                    # When there is a failure to update a question, we loop over to the next question. This means that the options of a given question will not be
                    # updated either as an option is tied to a question.
                    # Similarly, if there is a failure to update a question option, we loop over to the next question option and attempt to update that option as well
                    # If that fails, we proceed to to the next question option, and so on
                    # NOTE: we are using enumerate starting at 1 for these questions, if there is a question that is missing an order, then it will be provided from the
                    # enumeration function
                    for question_order, question_request in enumerate(
                        survey_question_requests, start=1
                    ):
                        question_identifier = question_request.identifier
                        # this question may have options that need to be either updated or created
                        question_options = question_request.options

                        # if there is a question identifier then we check if there is an existing question
                        if question_identifier:
                            logger.info(
                                f"Updating question {question_identifier} for survey {survey_identifier}"
                            )

                            question_model = (
                                session.query(Question)
                                .filter_by(identifier=question_identifier)
                                .first()
                            )
                            if not question_model:
                                # we log, but do not exit the loop or throw an error we proceed to the next request
                                logger.warning(
                                    f"Question {question_identifier} does not exist when updating survey {survey_identifier}"
                                )
                                continue

                            # we update the fields of this question
                            question_model.text = (
                                question_request.text
                                if question_request.text
                                else question_model.text
                            )
                            question_model.question_type = (
                                question_request.question_type
                                if question_request.question_type
                                else question_model.question_type
                            )
                            question_model.order = (
                                question_request.order
                                if question_request.order
                                else question_model.order
                            )
                            question_model.is_required = (
                                question_request.is_required
                                if question_request.is_required
                                else question_model.is_required
                            )

                            session.add(question_model)
                        else:
                            logger.warning(
                                f"Question identifier is missing when updating survey {survey_identifier}. Attempting to create new question for survey {survey_identifier}"
                            )
                            # there is no question identifier, we create a new question for this survey if the details have been provided
                            try:
                                # we attempt to create a new question, but since the fields are optional in the request, there could be some failures.
                                # using the question entity allows us to validate on creation of this entity and if that fails, then we ignore this update citing
                                # validation errors on the provided values and skip over to the next record
                                new_question = QuestionEntity(
                                    survey_id=survey_identifier,
                                    text=question_request.text,
                                    question_type=question_request.question_type,
                                    order=question_request.order or question_order,
                                    required=question_request.required,
                                )

                                new_question_model = map_question_entity_to_model(
                                    new_question
                                )

                                # since the question identifier is non-existent, and we have successfully created a new question, we update the question identifier for
                                # use when creating options for this question if available
                                question_identifier = new_question.id.value

                                session.add(new_question_model)
                            except Exception as exc:
                                # we do not raise an exception yet as we are looping through multiple records, so, for this question, we simply log it as a failure and
                                # move on
                                logger.warning(
                                    f"Failed to create new question when updating survey {survey_identifier} with exception {exc}. Ignoring creating this question"
                                )
                                continue

                        # if this question has options being added we add them or update them
                        if len(question_options) > 0:
                            logger.info(
                                f"Updating {len(question_options)} question option{'s' if len(question_options) > 1 else ''} for survey {survey_identifier}"
                            )

                            # NOTE: similar to the questions, we are using enumerate starting at 1 for these options, if there is a question that is missing an order, then it will be provided from the
                            for option_value, question_option_request in enumerate(
                                question_request.options,
                                start=1,
                            ):
                                question_option_identifier = (
                                    question_option_request.identifier
                                )

                                # if a question option identifier has been provided, we update it
                                if question_option_identifier:
                                    logger.info(
                                        f"Updating question option {question_option_identifier} for survey {survey_identifier}"
                                    )
                                    question_option_model = (
                                        session.query(QuestionOption)
                                        .filter_by(
                                            identifier=question_option_identifier
                                        )
                                        .first()
                                    )
                                    if not question_option_model:
                                        # we log, but do not exit the loop or throw an error
                                        logger.warning(
                                            f"Question Option {question_option_identifier} does not exist when updating survey {survey_identifier}"
                                        )
                                        continue

                                    # we update the fields of this question option
                                    question_option_model.text = (
                                        question_option_request.text
                                        if question_option_request.text
                                        else question_option_model.text
                                    )
                                    question_option_model.value = (
                                        question_option_request.value
                                        if question_option_request.value
                                        else question_option_model.value
                                    )

                                    session.add(question_option_model)
                                else:
                                    # no identifier was provided, we create a new question option
                                    logger.warning(
                                        f"Question Option identifier is missing when updating survey {survey_identifier}. Attempting to create new question option for survey {survey_identifier}"
                                    )
                                    try:
                                        new_question_option = QuestionOptionEntity(
                                            question_id=question_identifier,
                                            text=question_option_request.text,
                                            value=question_option_request.value
                                            or option_value,
                                        )

                                        new_question_option_model = (
                                            map_question_option_entity_to_model(
                                                new_question_option
                                            )
                                        )

                                        session.add(new_question_option_model)
                                    except Exception as exc:
                                        # we do not raise an exception yet as we are looping through multiple records, so, for this question option, we simply log it as a failure and
                                        # move on
                                        logger.warning(
                                            f"Failed to create new question option when updating survey {survey_identifier} with exception {exc}. Ignoring creating this question option"
                                        )
                                        continue

                session.add(survey_model)
                session.commit()
                return map_survey_model_to_entity(survey_model)
        except Exception as exc:
            logger.error(
                f"Failed to update survey {request.identifier} with exception {exc}"
            )
            raise exc


def survey_write_repository_dep(
    db_client: DatabaseClientDep,
) -> SurveyWriteRepositoryPort:
    return SurveyWriteRepositoryAdapter(db_client)
