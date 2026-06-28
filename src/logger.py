"""Logging setup for Viyan Scraper Enterprise."""

from __future__ import annotations

import sys
from pathlib import Path

from loguru import logger

from src.constants import APP_NAME, LOGS_DIR


def setup_logger(log_level: str = "INFO", logs_dir: Path | None = None) -> None:
    """Configure Loguru logging for console and file output.

    Args:
        log_level: Minimum log level for console output.
        logs_dir: Directory where log files are stored.
    """
    target_dir = logs_dir or LOGS_DIR
    target_dir.mkdir(parents=True, exist_ok=True)

    logger.remove()
    logger.add(
        sys.stderr,
        level=log_level.upper(),
        format=(
            "<green>{time:YYYY-MM-DD HH:mm:ss}</green> | "
            "<level>{level: <8}</level> | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - "
            "<level>{message}</level>"
        ),
        colorize=True,
    )
    logger.add(
        target_dir / "viyan_scraper_{time:YYYY-MM-DD}.log",
        level="DEBUG",
        rotation="00:00",
        retention="14 days",
        compression="zip",
        encoding="utf-8",
        format=(
            "{time:YYYY-MM-DD HH:mm:ss.SSS} | {level: <8} | "
            "{name}:{function}:{line} - {message}"
        ),
    )
    logger.info("{} logging initialized", APP_NAME)


def get_logger():
    """Return the configured Loguru logger instance."""
    return logger
