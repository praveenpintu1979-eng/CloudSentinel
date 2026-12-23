"""Load JSON configuration files for CloudSentinel Mini."""

import json
from pathlib import Path


class ConfigLoadError(Exception):
    """Raised when a configuration file cannot be loaded."""


def load_config(file_path):
    """Load a JSON file and return its top-level object.

    Args:
        file_path: A string or pathlib.Path pointing to a JSON file.

    Raises:
        ConfigLoadError: If the file is missing, unreadable, invalid JSON,
            or does not contain a JSON object.
    """
    path = Path(file_path)

    try:
        with path.open("r", encoding="utf-8") as file:
            config = json.load(file)

    except FileNotFoundError as error:
        raise ConfigLoadError(
            f"Configuration file not found: {path}"
        ) from error

    except json.JSONDecodeError as error:
        raise ConfigLoadError(
            f"Invalid JSON in configuration file: {path}"
        ) from error

    except OSError as error:
        raise ConfigLoadError(
            f"Could not read configuration file '{path}': {error}"
        ) from error

    if not isinstance(config, dict):
        raise ConfigLoadError(
            "Configuration file must contain a JSON object."
        )

    return config
