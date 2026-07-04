import tempfile
import unittest
from pathlib import Path

from report.html_report import render_html_report, write_html_report
from utils.result import fail_result, pass_result


class HtmlReportTests(unittest.TestCase):
    def test_render_html_report_contains_results(self):
        html = render_html_report(
            [
                pass_result("检查 A", "正常"),
                fail_result("检查 B", "异常", "修复 B", detail="<secret>"),
            ]
        )

        self.assertIn("<!doctype html>", html)
        self.assertIn("Codex Doctor 诊断报告", html)
        self.assertIn("检查 A", html)
        self.assertIn("修复 B", html)
        self.assertIn("&lt;secret&gt;", html)

    def test_write_html_report_creates_file(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            path = Path(temp_dir) / "report.html"
            written = write_html_report([pass_result("检查 A", "正常")], path)

            self.assertTrue(written.exists())
            self.assertIn("检查 A", written.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
