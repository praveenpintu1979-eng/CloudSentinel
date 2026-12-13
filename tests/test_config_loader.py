"""Unit tests for the CloudSentinel configuration loader."""

import json
import os
import tempfile
import unittest

from scanner.config_loader import load_config, ConfigLoadError


class TestConfigLoader(unittest.TestCase):

    def test_valid_json_is_loaded(self):
        config = {"debug": True}

        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False
        ) as file:
            json.dump(config, file)
            path = file.name

        try:
            self.assertEqual(load_config(path), config)
        finally:
            os.remove(path)

    def test_missing_file_is_rejected(self):
        with self.assertRaises(ConfigLoadError):
            load_config("missing_config_file.json")

    def test_invalid_json_is_rejected(self):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False
        ) as file:
            file.write('{"debug": true,,}')
            path = file.name

        try:
            with self.assertRaises(ConfigLoadError):
                load_config(path)
        finally:
            os.remove(path)

    def test_non_object_json_is_rejected(self):
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".json", delete=False
        ) as file:
            json.dump(["debug"], file)
            path = file.name

        try:
            with self.assertRaises(ConfigLoadError):
                load_config(path)
        finally:
            os.remove(path)


if __name__ == "__main__":
    unittest.main()
