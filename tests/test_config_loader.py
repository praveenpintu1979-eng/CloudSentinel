"""Unit tests for the CloudSentinel configuration loader."""

import tempfile
import unittest
from pathlib import Path

from scanner.config_loader import (
    ConfigFileNotFoundError,
    ConfigFormatError,
    ConfigReadError,
    load_config,
)


class TestConfigLoader(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.config_path = Path(self.temp_dir.name) / "config.json"

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_loads_valid_json_object(self):
        self.config_path.write_text(
            '{"debug": false, "https_enabled": true}',
            encoding="utf-8",
        )

        result = load_config(self.config_path)

        self.assertEqual(
            result,
            {"debug": False, "https_enabled": True},
        )

    def test_missing_file_raises_specific_error(self):
        with self.assertRaises(ConfigFileNotFoundError):
            load_config(self.config_path)

    def test_invalid_json_raises_format_error(self):
        self.config_path.write_text(
            '{"debug": true,,}',
            encoding="utf-8",
        )

        with self.assertRaises(ConfigFormatError):
            load_config(self.config_path)

    def test_non_object_json_raises_format_error(self):
        self.config_path.write_text(
            '["not", "an", "object"]',
            encoding="utf-8",
        )

        with self.assertRaises(ConfigFormatError):
            load_config(self.config_path)

    def test_invalid_utf8_raises_read_error(self):
        self.config_path.write_bytes(bytes([255, 254, 250]))

        with self.assertRaises(ConfigReadError):
            load_config(self.config_path)


if __name__ == "__main__":
    unittest.main()
