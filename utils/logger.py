import logging
import os

def get_logger():
    env = os.environ.get("APP_ENV", "dev").lower()
    logger = logging.getLogger("chess_game")
    logger.setLevel(logging.DEBUG if env == "dev" else logging.INFO)

    if not logger.handlers:
        handler = logging.StreamHandler()
        formatter = logging.Formatter("[%(levelname)s] %(message)s")
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
