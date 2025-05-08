import unittest
from faker import Faker

import pytest

from app.core.entities import UniqueId
from app.domain.entities import SurveyEntity, SurveyStatus, SurveyType
from app.repositories.models import Survey as SurveyModel

from app.repositories.survey_write_repository_adapter import (
    SurveyWriteRepositoryAdapter,
)

from tests.integration import BaseIntegrationTestCases

fake = Faker()


@pytest.mark.integration
class SurveyWriteRepositoryIntegrationTestCases(BaseIntegrationTestCases):
    def setUp(self) -> None:
        super().setUp()
        self.survey_write_repo = SurveyWriteRepositoryAdapter(self.database_client)

    def test_persists_a_valid_survey(self):
        """Test that a valid survey can be persisted"""
        identifier = UniqueId.next_id().value
        user_id = UniqueId.next_id().value
        title = fake.text()
        status = SurveyStatus.ACTIVE
        survey_type = SurveyType.NPS

        survey = SurveyEntity(
            identifier=identifier,
            created_by=user_id,
            title=title,
            status=status,
            survey_type=survey_type,
        )
        self.survey_write_repo.add(survey)

        with self.database_client.session as session:
            actual = session.query(SurveyModel).filter_by(identifier=identifier).first()
            self.assertIsNotNone(actual)

            self.assertEqual(identifier, actual.identifier)
            self.assertEqual(user_id, actual.user_id)
            self.assertEqual(title, actual.title)
            self.assertEqual(status, actual.status)
            self.assertEqual(survey_type, actual.survey_type)
            self.assertEqual("system", actual.updated_by)


if __name__ == "__main__":
    unittest.main()
