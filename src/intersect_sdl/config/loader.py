import os
import yaml
from dotenv import load_dotenv
from pydantic import ValidationError
from loguru import logger
from .schema import AppConfig


def load_yaml_config(path: str) -> dict[str, str | int]:
    with open(path, "r") as f:
        return yaml.safe_load(f)


def load_config() -> AppConfig:
    # Load from .env if it exists
    load_dotenv()

    # Start with file config
    config_path = os.getenv("CONFIG_FILE", "config.yaml")
    file_config = load_yaml_config(config_path) if os.path.exists(config_path) else {}
    # Environment overrides
    env_config = {
        key.lower(): os.getenv(key)
        for key in ["APP_NAME", "DEBUG", "LOG_LEVEL", "PORT", "DATABASE_URL"]
        if os.getenv(key) is not None
    }
    # Merge and create AppConfig
    merged: dict[str, str | int | None] = {**file_config, **env_config}

    try:
        return AppConfig.model_validate(merged)
    except ValidationError as e:
        logger.error("Invalid configuration:", e)
        raise
