import logging
from .logger import configure_logging

logger = logging.getLogger()

__all__ = ["configure_logging", "logger"]
