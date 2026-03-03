from loguru import logger
from pathlib import Path
from ..config.settings import settings


def setup_logging() -> None:
    log_dir = settings.storage_dir / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "app.log"

    logger.remove()
    logger.add(
        log_file,
        rotation="10 MB",
        retention="10 days",
        level="INFO",
        enqueue=True,
        backtrace=True,
        diagnose=False,
    )
    logger.add(
        sink=lambda msg: print(msg, end=""),
        level="INFO",
    )


def get_logger() -> "logger.__class__":
    return logger

