"""Unit tests for CloudSentinel validation and detection."""

import unittest

from scanner.detection import detect_misconfigurations, validate_config


VALID_CONFIG = {
    "debug": True,
    "https_enabled": False,
    "password_auth": True,
    "public_access": True,
    "encryption_enabled": False,
    "firewall_enabled": True,
}


class TestConfigValidation(unittest.TestCase):
    def test_valid_config_has_no_errors(self):
        self.assertEqual(validate_config(VALID_CONFIG), [])

    def test_missing_key_is_reported(self):
        config = VALID_CONFIG.copy()
        del config["firewall_enabled"]
        errors = validate_config(config)
        self.assertEqual(len(errors), 1)
        self.assertIn("firewall_enabled", errors[0])

    def test_non_boolean_value_is_reported(self):
        config = VALID_CONFIG.copy()
        config["debug"] = "true"
        errors = validate_config(config)
        self.assertEqual(len(errors), 1)
        self.assertIn("debug", errors[0])

    def test_non_dictionary_config_is_rejected(self):
        self.assertTrue(validate_config(None))


class TestDetection(unittest.TestCase):
    def test_sample_config_has_four_findings(self):
        self.assertEqual(len(detect_misconfigurations(VALID_CONFIG)), 4)

    def test_password_authentication_alone_is_not_flagged(self):
        config = {
            "debug": False,
            "https_enabled": True,
            "password_auth": True,
            "public_access": False,
            "encryption_enabled": True,
            "firewall_enabled": True,
        }
        self.assertEqual(detect_misconfigurations(config), [])

    def test_safe_config_has_no_findings(self):
        safe_config = {
            "debug": False,
            "https_enabled": True,
            "password_auth": False,
            "public_access": False,
            "encryption_enabled": True,
            "firewall_enabled": True,
        }
        self.assertEqual(detect_misconfigurations(safe_config), [])


if __name__ == "__main__":
    unittest.main()
