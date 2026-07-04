import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fixes.auto_fix import run_fixes


class AutoFixTests(unittest.TestCase):
    def test_fix_creates_missing_config(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.dict(os.environ, {"CODEX_DOCTOR_HOME": temp_dir}):
                results = run_fixes()
                config_path = Path(temp_dir) / "config.toml"

                self.assertTrue(any(result.status == "pass" for result in results))
                self.assertTrue(config_path.exists())
                self.assertIn('model = "gpt-5.5"', config_path.read_text(encoding="utf-8"))

    def test_fix_updates_model_and_backs_up(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            config_path = Path(temp_dir) / "config.toml"
            config_path.write_text('model = "agnes-2.0"\n', encoding="utf-8")

            with patch.dict(os.environ, {"CODEX_DOCTOR_HOME": temp_dir}):
                run_fixes()
                backups = list((Path(temp_dir) / "backups").glob("*/config.toml"))

            self.assertIn('model = "gpt-5.5"', config_path.read_text(encoding="utf-8"))
            self.assertTrue(backups)
            self.assertIn("agnes-2.0", backups[0].read_text(encoding="utf-8"))

    def test_fix_moves_cache_to_backup(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            cache_dir = Path(temp_dir) / "cache"
            cache_dir.mkdir()
            (cache_dir / "item").write_text("cache", encoding="utf-8")

            with patch.dict(os.environ, {"CODEX_DOCTOR_HOME": temp_dir}):
                run_fixes()
                moved = list((Path(temp_dir) / "backups").glob("*/cache/item"))

            self.assertFalse(cache_dir.exists())
            self.assertTrue(moved)

    def test_fix_warns_for_sensitive_and_external_items(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.dict(os.environ, {"CODEX_DOCTOR_HOME": temp_dir}):
                results = run_fixes()

        messages = "\n".join(result.message for result in results)
        self.assertIn("API Key 属于敏感凭据", messages)
        self.assertIn("ChatGPT Desktop 需要用户手动安装", messages)
        self.assertIn("Claude Code 需要用户手动安装", messages)


if __name__ == "__main__":
    unittest.main()
