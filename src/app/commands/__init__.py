"""
This module houses stand-alone commands that can be run from a command line interface.
"""

from app import bootstrap
from app.settings import get_settings

settings = get_settings()

bootstrap(settings)
