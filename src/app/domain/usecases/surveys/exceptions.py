from app.core.exceptions import EntityNotFoundException

# Survey exceptions

class CreateSurveyException(Exception):
    """Create Survey Exception"""


class SurveyNotFoundError(EntityNotFoundException):
    entity_name: str = "Survey"


class SurveyAlreadyExistsError(Exception):
    """Survey already exists exception"""

class GetSurveyByIdException(Exception):
    """Get Survey by ID Exception"""


class GetAllSurveysException(Exception):
    """Get All Surveys Exception"""


class UpdateSurveyException(Exception):
    """Update Survey Exception"""


class DeleteSurveyException(Exception):
    """Delete Survey exception"""

    
class GetSurveyException(Exception):
    """Get Survey Exception"""
