import unittest

from report.zh_report import render_report
from utils.result import fail_result, pass_result, warn_result


class ReportTests(unittest.TestCase):
    def test_report_contains_summary_and_safety_notice(self):
        report = render_report(
            [
                pass_result("检查 A", "正常"),
                warn_result("检查 B", "注意", "建议 B"),
                fail_result("检查 C", "异常", "建议 C"),
            ]
        )

        self.assertIn("Codex Doctor 诊断报告", report)
        self.assertIn("专业版体验报告", report)
        self.assertIn("健康评分", report)
        self.assertIn("总耗时", report)
        self.assertIn("检查总览", report)
        self.assertIn("修复建议", report)
        self.assertIn("建议 B", report)
        self.assertIn("建议 C", report)
        self.assertIn("普通检查模式不会修改文件", report)
        self.assertIn("会先备份", report)


if __name__ == "__main__":
    unittest.main()
