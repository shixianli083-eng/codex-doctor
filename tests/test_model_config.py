import unittest

from checks.model_config import check_agnes_model, check_gpt55_model
from utils.result import pass_result


def config_result(content):
    return pass_result(
        "config",
        "ok",
        data={"path": "/tmp/config.toml", "content": content},
    )


class ModelConfigTests(unittest.TestCase):
    def test_gpt55_model_passes(self):
        result = check_gpt55_model(config_result('model = "gpt-5.5"\n'))

        self.assertEqual(result.status, "pass")
        self.assertEqual(result.data["model"], "gpt-5.5")

    def test_agnes_model_is_detected(self):
        result = check_agnes_model(config_result('model = "agnes-2.0"\n'))

        self.assertEqual(result.status, "pass")
        self.assertEqual(result.data["model"], "agnes-2.0")

    def test_missing_gpt55_fails(self):
        result = check_gpt55_model(config_result('model = "agnes-2.0"\n'))

        self.assertEqual(result.status, "fail")


if __name__ == "__main__":
    unittest.main()

