"""Load and validate configuration files for CloudSentinel Mini."""

import json
from pathlib import Path


class ConfigLoadError(Exception):
    """Base exception for configuration loading failures."""


class ConfigFileNotFoundError(ConfigLoadError):
    """Raised when the requested configuration file does not exist."""


class ConfigFormatError(ConfigLoadError):
    """Raised when configuration content is invalid JSON or the wrong shape."""


class ConfigReadError(ConfigLoadError):
    """Raised when a configuration file cannot be read."""


def load_config(file_path):
    """Load a JSON configuration file and return its dictionary."""
    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            config = json.load(file)

    except FileNotFoundError as error:
        raise ConfigFileNotFoundError(
            f"Configuration file not found: {path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ConfigFormatError(
            f"Invalid JSON in {path} at line {error.lineno}, "
            f"column {error.colno}: {error.msg}"
        ) from error

    except (OSError, UnicodeDecodeError) as error:
        raise ConfigReadError(
            f"Could not read configuration file {path}: {error}"
        ) from error

    if not isinstance(config, dict):
        raise ConfigFormatError(
            "Configuration file must contain a JSON object."
        )

    return config
