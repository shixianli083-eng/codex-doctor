import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class VercelConfigTests(unittest.TestCase):
    def test_vercel_entry_files_exist(self):
        self.assertTrue((ROOT / "vercel.json").is_file())
        self.assertTrue((ROOT / "public" / "index.html").is_file())
        self.assertTrue((ROOT / "api" / "health.py").is_file())

    def test_vercel_routes_root_to_public_index(self):
        config = json.loads((ROOT / "vercel.json").read_text(encoding="utf-8"))
        routes = config["routes"]

        self.assertIn(
            {"src": "/(.*)", "dest": "/public/index.html"},
            routes,
        )
        self.assertIn(
            {"src": "/api/health", "dest": "/api/health.py"},
            routes,
        )


if __name__ == "__main__":
    unittest.main()
