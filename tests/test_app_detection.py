import unittest
from unittest.mock import patch

from checks.app_detection import check_claude_code


class AppDetectionTests(unittest.TestCase):
    def test_missing_claude_code_warns(self):
        with patch("checks.app_detection.shutil.which", return_value=None):
            result = check_claude_code()

        self.assertEqual(result.status, "warn")


if __name__ == "__main__":
    unittest.main()
