import logging
import sys

from app.config.config import env


def setup_logging():
    logging.basicConfig(
        level=env.LOG_LEVEL.upper(),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.StreamHandler(sys.stdout)],
    )
