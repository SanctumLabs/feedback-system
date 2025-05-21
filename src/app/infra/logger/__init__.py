import logging
from app.infra.logger.logger import configure_logging

logger = logging.getLogger()

__all__ = ["configure_logging", "logger"]
