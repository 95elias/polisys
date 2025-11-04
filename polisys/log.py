from enum import Enum
import logging
from pathlib import Path
import os
import sys

logging_initialized = False


class LogLevel(Enum):
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"


# pylint: disable=invalid-name
logging_initialized = False


def get_logger(name: str) -> logging.Logger:
    """Returns a logging instance with the given name."""
    if not logging_initialized:
        setup_logging(LogLevel.INFO)

    return logging.getLogger(name)


def setup_logging(log_level: LogLevel):
    """Set up logging to stdout and a file for the CLI."""

    # pylint: disable=global-statement
    global logging_initialized
    if logging_initialized:
        return
    logging_initialized = True

    logger = logging.getLogger()
    logger.setLevel(log_level.value)

    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(log_level.value)
    console_formatter = logging.Formatter("%(levelname)s - %(message)s")
    console_handler.setFormatter(console_formatter)
    logger.addHandler(console_handler)
