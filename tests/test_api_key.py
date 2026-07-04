import os
import unittest
from unittest.mock import patch

from checks.api_key import check_api_keys


class ApiKeyTests(unittest.TestCase):
    def test_detects_openai_api_key_without_exposing_full_value(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "sk-test-1234567890"}, clear=True):
            result = check_api_keys()

        self.assertEqual(result.status, "pass")
        self.assertIn("OPENAI_API_KEY", result.detail)
        self.assertNotIn("sk-test-1234567890", result.detail)

    def test_missing_api_key_warns(self):
        with patch.dict(os.environ, {}, clear=True):
            result = check_api_keys()

        self.assertEqual(result.status, "warn")


if __name__ == "__main__":
    unittest.main()
