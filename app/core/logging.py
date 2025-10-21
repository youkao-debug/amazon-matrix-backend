import logging
from typing import Optional


def setup_logging(level: str = "INFO") -> None:
    # Basic configuration for application and uvicorn loggers
    log_level = getattr(logging, level.upper(), logging.INFO)
    logging.basicConfig(
        level=log_level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

    # Align uvicorn loggers with our configuration
    for logger_name in ("uvicorn", "uvicorn.error", "uvicorn.access"):
        logger = logging.getLogger(logger_name)
        logger.setLevel(log_level)


def get_logger(name: Optional[str] = None) -> logging.Logger:
    return logging.getLogger(name)
