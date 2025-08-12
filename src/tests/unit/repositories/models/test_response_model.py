import unittest
from datetime import datetime, timezone
import pytest
from faker import Faker
from app.core.entities import UniqueId
from app.domain.entities import SurveyStatus, SurveyType, QuestionType
from app.repositories.models import Question, Survey, Response
from tests.unit.repositories.models import BaseModelTestCases

fake = Faker()


@pytest.mark.unit
class ResponseModelTestCases(BaseModelTestCases):
    def test_valid_response_is_persisted(self):
        """Test that a valid response to a survey can be persisted"""
        with self.session() as session:
            # create the survey
            survey_identifier = UniqueId.next_id().value
            user_id = UniqueId.next_id().value
            title = fake.text()
            status = SurveyStatus.ACTIVE
            survey_type = SurveyType.NPS

            survey = Survey(
                identifier=survey_identifier,
                user_id=user_id,
                title=title,
                status=status,
                survey_type=survey_type,
            )

            session.add(survey)
            session.commit()

            # create the question

            question_identifier = UniqueId.next_id().value
            question_type = QuestionType.RATING
            order = 1
            text = fake.text()
            is_required = fake.boolean()

            question = Question(
                identifier=question_identifier,
                survey_id=survey_identifier,
                text=text,
                question_type=question_type,
                order=order,
                is_required=is_required,
            )

            session.add(question)
            session.commit()

            # create the response

            response_identifier = UniqueId.next_id().value
            responder_id = UniqueId.next_id().value
            score = 1
            feedback = fake.text()

            response = Response(
                identifier=response_identifier,
                user_id=responder_id,
                survey_id=survey_identifier,
                feedback=feedback,
                score=score,
            )

            session.add(response)
            session.commit()

            actual_response = (
                session.query(Response)
                .filter_by(identifier=response_identifier)
                .first()
            )

            self.assertEqual(response_identifier, actual_response.identifier)
            self.assertEqual(survey_identifier, actual_response.survey_id)
            self.assertEqual(feedback, actual_response.feedback)
            self.assertEqual(score, actual_response.score)

            # check that the survey has the question persisted
            actual_survey = (
                session.query(Survey).filter_by(identifier=survey_identifier).first()
            )

            self.assertEqual(1, len(actual_survey.questions))
            self.assertEqual(1, len(actual_survey.responses))

    def test_2_valid_responses_can_be_persisted(self):
        """Test that 2 valid responses can be persisted for one survey"""
        with self.session() as session:
            survey_identifier = UniqueId.next_id().value
            user_id = UniqueId.next_id().value
            title = fake.text()
            status = SurveyStatus.ACTIVE
            survey_type = SurveyType.NPS

            survey = Survey(
                identifier=survey_identifier,
                user_id=user_id,
                title=title,
                status=status,
                survey_type=survey_type,
            )

            session.add(survey)
            session.commit()

            # create the response

            response_identifier = UniqueId.next_id().value
            responder_id = UniqueId.next_id().value
            score = 1
            feedback = fake.text()

            response = Response(
                identifier=response_identifier,
                user_id=responder_id,
                survey_id=survey_identifier,
                feedback=feedback,
                score=score,
                updated_at=datetime.now(timezone.utc)
            )

            response_identifier_two = UniqueId.next_id().value
            responder_id_two = UniqueId.next_id().value
            score_two = 1
            feedback_two = fake.text()

            response_two = Response(
                identifier=response_identifier_two,
                user_id=responder_id_two,
                survey_id=survey_identifier,
                feedback=feedback_two,
                score=score_two,
                updated_at=datetime.now(timezone.utc)
            )

            session.add(response)
            session.add(response_two)
            session.commit()

            actual_response_one = (
                session.query(Response)
                .filter_by(identifier=response_identifier)
                .first()
            )
            actual_response_two = (
                session.query(Response)
                .filter_by(identifier=response_identifier_two)
                .first()
            )

            self.assertEqual(response_identifier, actual_response_one.identifier)
            self.assertEqual(survey_identifier, actual_response_one.survey_id)
            self.assertEqual(feedback, actual_response_one.feedback)
            self.assertEqual(score, actual_response_one.score)
            self.assertIsNotNone(actual_response_one.created_at)
            self.assertIsNone(actual_response_one.deleted_at)
            self.assertIsNotNone(actual_response_one.updated_at)

            self.assertEqual(response_identifier_two, actual_response_two.identifier)
            self.assertEqual(survey_identifier, actual_response_two.survey_id)
            self.assertEqual(feedback_two, actual_response_two.feedback)
            self.assertEqual(score_two, actual_response_two.score)
            self.assertIsNotNone(actual_response_two.created_at)
            self.assertIsNone(actual_response_two.deleted_at)
            self.assertIsNotNone(actual_response_two.updated_at)

            # check that the survey has the question persisted
            actual_survey = (
                session.query(Survey).filter_by(identifier=survey_identifier).first()
            )

            self.assertEqual(2, len(actual_survey.responses))

    def test_2_valid_duplicate_responses_can_not_be_persisted(self):
        """Test that 2 valid duplicate responses for a given survey from the same user can be persisted based on the user & survey"""
        with self.session() as session:
            survey_identifier = UniqueId.next_id().value
            user_id = UniqueId.next_id().value
            title = fake.text()
            status = SurveyStatus.ACTIVE
            survey_type = SurveyType.NPS

            survey = Survey(
                identifier=survey_identifier,
                user_id=user_id,
                title=title,
                status=status,
                survey_type=survey_type,
            )

            session.add(survey)
            session.commit()
            response_identifier = UniqueId.next_id().value
            responder_id = UniqueId.next_id().value
            score = 1
            feedback = fake.text()

            response = Response(
                identifier=response_identifier,
                user_id=responder_id,
                survey_id=survey_identifier,
                feedback=feedback,
                score=score,
            )

            response_identifier_two = UniqueId.next_id().value

            response_two = Response(
                identifier=response_identifier_two,
                user_id=responder_id,
                survey_id=survey_identifier,
                feedback=feedback,
                score=score,
            )

            session.add(response)
            session.add(response_two)
            
            # does not raise an exception
            session.commit()


if __name__ == "__main__":
    unittest.main()
