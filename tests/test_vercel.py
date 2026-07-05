import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class VercelConfigTests(unittest.TestCase):
    def test_vercel_uses_zero_config_entry_files(self):
        self.assertFalse((ROOT / "vercel.json").exists())
        self.assertTrue((ROOT / "public" / "index.html").is_file())
        self.assertTrue((ROOT / "api" / "health.py").is_file())

    def test_public_index_is_web_entry(self):
        html = (ROOT / "public" / "index.html").read_text(encoding="utf-8")

        self.assertIn("<title>Codex Doctor</title>", html)
        self.assertIn("Codex Doctor", html)


if __name__ == "__main__":
    unittest.main()
