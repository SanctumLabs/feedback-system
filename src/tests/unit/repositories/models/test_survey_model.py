import unittest
import pytest
from faker import Faker
from app.core.entities import UniqueId
from app.domain.entities import SurveyStatus, SurveyType
from app.repositories.models import Survey
from tests.unit.repositories.models import BaseModelTestCases

fake = Faker()


@pytest.mark.unit
class SurveyModelTestCases(BaseModelTestCases):

    def test_valid_survey_is_persisted(self):
        """Test that a valid survey can be persisted"""
        with self.session() as session:
            identifier = UniqueId.next_id().value
            user_id = UniqueId.next_id().value
            title = fake.text()
            status = SurveyStatus.ACTIVE
            survey_type = SurveyType.NPS

            survey = Survey(
                identifier=identifier,
                user_id=user_id,
                title=title,
                status=status,
                survey_type=survey_type,
            )

            session.add(survey)
            session.commit()

            actual = session.query(Survey).filter_by(identifier=identifier).first()

            self.assertEqual(identifier, actual.identifier)
            self.assertEqual(user_id, actual.user_id)
            self.assertEqual(title, actual.title)
            self.assertEqual(status, actual.status)
            self.assertEqual(survey_type, actual.survey_type)
            self.assertEqual("system", actual.updated_by)

    def test_2_valid_surveys_can_be_persisted(self):
        """Test that 2 valid Surveys can be persisted"""
        with self.session() as session:
            identifier_one = UniqueId.next_id().value
            user_id_one = UniqueId.next_id().value
            title_one = fake.text()
            status_one = SurveyStatus.ACTIVE
            survey_type_one = SurveyType.NPS

            survey_one = Survey(
                identifier=identifier_one,
                user_id=user_id_one,
                title=title_one,
                status=status_one,
                survey_type=survey_type_one,
            )

            identifier_two = UniqueId.next_id().value
            user_id_two = UniqueId.next_id().value
            title_two = fake.text()
            status_two = SurveyStatus.ACTIVE
            survey_type_two = SurveyType.NPS

            survey_two = Survey(
                identifier=identifier_two,
                user_id=user_id_two,
                title=title_two,
                status=status_two,
                survey_type=survey_type_two,
            )

            session.add(survey_one)
            session.add(survey_two)
            session.commit()

            actual_one = (
                session.query(Survey).filter_by(identifier=identifier_one).first()
            )
            actual_two = (
                session.query(Survey).filter_by(identifier=identifier_two).first()
            )

            self.assertEqual(identifier_one, actual_one.identifier)
            self.assertEqual(user_id_one, actual_one.user_id)
            self.assertEqual(title_one, actual_one.title)
            self.assertEqual(status_one, actual_one.status)
            self.assertEqual(survey_type_one, actual_one.survey_type)
            self.assertEqual("system", actual_one.updated_by)

            self.assertEqual(identifier_two, actual_two.identifier)
            self.assertEqual(user_id_two, actual_two.user_id)
            self.assertEqual(title_two, actual_two.title)
            self.assertEqual(status_two, actual_two.status)
            self.assertEqual(survey_type_two, actual_two.survey_type)
            self.assertEqual("system", actual_two.updated_by)

    def test_2_valid_duplicate_surveys_can_not_be_persisted(self):
        """Test that 2 valid duplicate Surveys can not be persisted"""
        with self.session() as session:
            identifier = UniqueId.next_id().value
            user_id = UniqueId.next_id().value
            title = fake.text()
            status = SurveyStatus.ACTIVE
            survey_type = SurveyType.NPS

            survey_one = Survey(
                identifier=identifier,
                user_id=user_id,
                title=title,
                status=status,
                survey_type=survey_type,
            )

            survey_two = Survey(
                identifier=identifier,
                user_id=user_id,
                title=title,
                status=status,
                survey_type=survey_type,
            )

            session.add(survey_one)
            session.add(survey_two)

            with self.assertRaises(Exception):
                session.commit()


if __name__ == "__main__":
    unittest.main()
