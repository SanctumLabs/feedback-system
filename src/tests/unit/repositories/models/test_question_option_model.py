import unittest
import pytest
from faker import Faker
from app.core.entities import UniqueId
from app.domain.entities import SurveyStatus, SurveyType, QuestionType
from app.repositories.models import Question, Survey, QuestionOption
from tests.unit.repositories.models import BaseModelTestCases

fake = Faker()


@pytest.mark.unit
class QuestionOptionModelTestCases(BaseModelTestCases):
    def test_valid_question_options_are_persisted(self):
        """Test that a valid question options can be persisted"""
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
            option_text = fake.text()
            is_required = fake.boolean()

            question = Question(
                identifier=question_identifier,
                survey_id=survey_identifier,
                text=option_text,
                question_type=question_type,
                order=order,
                is_required=is_required,
            )

            session.add(question)
            session.commit()

            # create the question option

            question_option_identifier = UniqueId.next_id().value
            option_text = fake.text()
            value = 1

            question_option = QuestionOption(
                identifier=question_option_identifier,
                question_id=question_identifier,
                text=option_text,
                value=value,
            )

            session.add(question_option)
            session.commit()

            actual_question = (
                session.query(Question)
                .filter_by(identifier=question_identifier)
                .first()
            )
            actual_question_option = (
                session.query(QuestionOption)
                .filter_by(identifier=question_option_identifier)
                .first()
            )
            actual_survey = (
                session.query(Survey).filter_by(identifier=survey_identifier).first()
            )

            self.assertEqual(
                question_option_identifier, actual_question_option.identifier
            )
            self.assertEqual(question_identifier, actual_question_option.question_id)
            self.assertEqual(option_text, actual_question_option.text)
            self.assertEqual(value, actual_question_option.value)
            self.assertEqual("system", actual_question_option.updated_by)

            # check that the survey has the question persisted
            self.assertEqual(1, len(actual_survey.questions))
            self.assertEqual(1, len(actual_question.options))

    def test_2_valid_question_options_can_be_persisted(self):
        """Test that 2 valid question options can be persisted for one question"""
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

            # create the question option

            question_option_identifier = UniqueId.next_id().value
            option_text = fake.text()
            value = 1

            question_option = QuestionOption(
                identifier=question_option_identifier,
                question_id=question_identifier,
                text=option_text,
                value=value,
            )

            question_option_identifier_two = UniqueId.next_id().value
            option_text_two = fake.text()
            value_two = 2

            question_option_two = QuestionOption(
                identifier=question_option_identifier_two,
                question_id=question_identifier,
                text=option_text_two,
                value=value_two,
            )

            session.add(question_option)
            session.add(question_option_two)

            session.commit()

            actual_question = (
                session.query(Question)
                .filter_by(identifier=question_identifier)
                .first()
            )
            actual_survey = (
                session.query(Survey).filter_by(identifier=survey_identifier).first()
            )

            actual_question_option = (
                session.query(QuestionOption)
                .filter_by(identifier=question_option_identifier)
                .first()
            )
            actual_question_option_two = (
                session.query(QuestionOption)
                .filter_by(identifier=question_option_identifier_two)
                .first()
            )

            self.assertEqual(
                question_option_identifier, actual_question_option.identifier
            )
            self.assertEqual(question_identifier, actual_question_option.question_id)
            self.assertEqual(option_text, actual_question_option.text)
            self.assertEqual(value, actual_question_option.value)
            self.assertEqual("system", actual_question_option.updated_by)

            self.assertEqual(
                question_option_identifier_two, actual_question_option_two.identifier
            )
            self.assertEqual(
                question_identifier, actual_question_option_two.question_id
            )
            self.assertEqual(option_text_two, actual_question_option_two.text)
            self.assertEqual(value_two, actual_question_option_two.value)
            self.assertEqual("system", actual_question_option_two.updated_by)

            # check that the survey has the question persisted
            self.assertEqual(1, len(actual_survey.questions))
            self.assertEqual(2, len(actual_question.options))

    def test_2_valid_duplicate_question_options_can_not_be_persisted(self):
        """Test that 2 valid duplicate question options for a given question in a survey can not be persisted based on the question, text, value"""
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

            # question options

            question_option_identifier = UniqueId.next_id().value
            option_text = fake.text()
            value = 1

            question_option = QuestionOption(
                identifier=question_option_identifier,
                question_id=question_identifier,
                text=option_text,
                value=value,
            )

            question_option_two = QuestionOption(
                identifier=UniqueId.next_id().value,
                question_id=question_identifier,
                text=option_text,
                value=value,
            )

            session.add(question_option)
            session.add(question_option_two)

            with self.assertRaises(Exception):
                session.commit()


if __name__ == "__main__":
    unittest.main()
