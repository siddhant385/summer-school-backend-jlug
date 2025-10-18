# app/core/logger.py

import logging
import sys

# Import the central settings object
from .config import settings

# Check for colorlog availability
try:
    from colorlog import ColoredFormatter
    COLORLOG_AVAILABLE = True
except ImportError:
    COLORLOG_AVAILABLE = False

def setup_logger(name: str) -> logging.Logger:
    """Sets up a customized logger using only console output (PythonAnywhere handles log rotation)."""

    logger = logging.getLogger(name)
    logger.setLevel(settings.LOG_LEVEL.upper())

    # Prevent adding duplicate handlers
    if not logger.handlers:
        base_format = "%(asctime)s | %(levelname)-8s | %(name)s:%(lineno)d - %(message)s"

        # Console Handler (stdout)
        ch = logging.StreamHandler(sys.stdout)
        if COLORLOG_AVAILABLE:
            color_format = "%(log_color)s" + base_format
            formatter = ColoredFormatter(color_format)
        else:
            formatter = logging.Formatter(base_format)

        ch.setFormatter(formatter)
        logger.addHandler(ch)

    logger.propagate = False
    return logger

# Example usage
log = setup_logger(__name__)
log.info("Logger setup is complete.")
