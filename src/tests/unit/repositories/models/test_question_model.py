import unittest
import pytest
from faker import Faker
from app.core.entities import UniqueId
from app.domain.entities import SurveyStatus, SurveyType, QuestionType
from app.repositories.models import Question, Survey
from tests.unit.repositories.models import BaseModelTestCases

fake = Faker()


@pytest.mark.unit
class QuestionModelTestCases(BaseModelTestCases):
    def test_valid_question_is_persisted(self):
        """Test that a valid question can be persisted"""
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

            actual_question = (
                session.query(Question)
                .filter_by(identifier=question_identifier)
                .first()
            )

            self.assertEqual(question_identifier, actual_question.identifier)
            self.assertEqual(survey_identifier, actual_question.survey_id)
            self.assertEqual(text, actual_question.text)
            self.assertEqual(question_type, actual_question.question_type)
            self.assertEqual(order, actual_question.order)
            self.assertEqual(is_required, actual_question.is_required)
            self.assertEqual("system", actual_question.updated_by)

            # check that the survey has the question persisted
            actual_survey = (
                session.query(Survey).filter_by(identifier=survey_identifier).first()
            )

            self.assertEqual(1, len(actual_survey.questions))

    def test_2_valid_questions_can_be_persisted(self):
        """Test that 2 valid questions can be persisted for one survey"""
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

            question_identifier_one = UniqueId.next_id().value
            question_type_one = QuestionType.RATING
            order_one = 1
            text_one = fake.text()
            is_required_one = fake.boolean()

            question_one = Question(
                identifier=question_identifier_one,
                survey_id=survey_identifier,
                text=text_one,
                question_type=question_type_one,
                order=order_one,
                is_required=is_required_one,
            )

            question_identifier_two = UniqueId.next_id().value
            question_type_two = QuestionType.RATING
            order_two = 2
            text_two = fake.text()
            is_required_two = fake.boolean()

            question_two = Question(
                identifier=question_identifier_two,
                survey_id=survey_identifier,
                text=text_two,
                question_type=question_type_two,
                order=order_two,
                is_required=is_required_two,
            )

            session.add(question_one)
            session.add(question_two)
            session.commit()

            actual_question_one = (
                session.query(Question)
                .filter_by(identifier=question_identifier_one)
                .first()
            )
            actual_question_two = (
                session.query(Question)
                .filter_by(identifier=question_identifier_two)
                .first()
            )

            self.assertEqual(question_identifier_one, actual_question_one.identifier)
            self.assertEqual(survey_identifier, actual_question_one.survey_id)
            self.assertEqual(text_one, actual_question_one.text)
            self.assertEqual(question_type_one, actual_question_one.question_type)
            self.assertEqual(order_one, actual_question_one.order)
            self.assertEqual(is_required_one, actual_question_one.is_required)
            self.assertEqual("system", actual_question_one.updated_by)

            self.assertEqual(question_identifier_two, actual_question_two.identifier)
            self.assertEqual(survey_identifier, actual_question_two.survey_id)
            self.assertEqual(text_two, actual_question_two.text)
            self.assertEqual(question_type_two, actual_question_two.question_type)
            self.assertEqual(order_two, actual_question_two.order)
            self.assertEqual(is_required_two, actual_question_two.is_required)
            self.assertEqual("system", actual_question_two.updated_by)

            # check that the survey has the question persisted
            actual_survey = (
                session.query(Survey).filter_by(identifier=survey_identifier).first()
            )

            self.assertEqual(2, len(actual_survey.questions))

    def test_2_valid_duplicate_questions_can_not_be_persisted(self):
        """Test that 2 valid duplicate questions for a given survey can not be persisted based on the survey, text, type and order"""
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

            question_identifier = UniqueId.next_id().value
            question_identifier_two = UniqueId.next_id().value
            question_type = QuestionType.RATING
            order = 1
            text = fake.text()
            is_required = fake.boolean()

            question_one = Question(
                identifier=question_identifier,
                survey_id=survey_identifier,
                text=text,
                question_type=question_type,
                order=order,
                is_required=is_required,
            )

            question_two = Question(
                identifier=question_identifier_two,
                survey_id=survey_identifier,
                text=text,
                question_type=question_type,
                order=order,
                is_required=is_required,
            )

            session.add(question_one)
            session.add(question_two)

            with self.assertRaises(Exception):
                session.commit()


if __name__ == "__main__":
    unittest.main()
