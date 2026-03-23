"""Logging configuration for the ETL pipeline."""

import logging
from pathlib import Path


def setup_logger(log_file_path: Path) -> logging.Logger:
    """Create and configure a logger that writes to console and file."""
    log_file_path.parent.mkdir(parents=True, exist_ok=True)

    logger = logging.getLogger("etl_pipeline")
    logger.setLevel(logging.INFO)
    logger.propagate = False

    if logger.handlers:
        return logger

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
    file_handler.setFormatter(formatter)

    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)

    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger
