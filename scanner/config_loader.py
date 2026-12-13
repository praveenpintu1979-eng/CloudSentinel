"""Load and validate configuration files for CloudSentinel Mini."""

import json


class ConfigLoadError(Exception):
    """Raised when a configuration file cannot be loaded."""


def load_config(file_path):
    """Load a JSON configuration file and return its dictionary."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            config = json.load(file)

    except FileNotFoundError:
        raise ConfigLoadError(
            f"Configuration file not found: {file_path}"
        )

    except json.JSONDecodeError:
        raise ConfigLoadError(
            f"Invalid JSON in configuration file: {file_path}"
        )

    except OSError as error:
        raise ConfigLoadError(
            f"Could not read configuration file: {error}"
        )

    if not isinstance(config, dict):
        raise ConfigLoadError(
            "Configuration file must contain a JSON object."
        )

    return config
