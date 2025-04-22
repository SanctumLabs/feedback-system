from app.core.exceptions import EntityNotFoundException

# Survey Response exceptions

class CreateSurveyResponseException(Exception):
    """Create Survey Response Exception"""


class SurveyResponseNotFoundError(EntityNotFoundException):
    entity_name: str = "Response"


class SurveyResponseAlreadyExistsError(Exception):
    """Survey response already exists exception"""

class GetSurveyResponseByIdException(Exception):
    """Get Survey response by ID Exception"""


class GetAllSurveyResponsesException(Exception):
    """Get All Surveys Responses Exception"""


class UpdateSurveyResponseException(Exception):
    """Update Survey Response Exception"""


class DeleteSurveyResponseException(Exception):
    """Delete Survey response exception"""

    
class GetSurveyResponseException(Exception):
    """Get Survey Response Exception"""
