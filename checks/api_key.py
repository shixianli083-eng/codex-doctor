import os

from utils.result import pass_result, warn_result


API_KEY_NAMES = [
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "CODEX_API_KEY",
]


def _mask_key(value):
    if not value:
        return ""
    if len(value) <= 10:
        return "***"
    return value[:4] + "..." + value[-4:]


def check_api_keys():
    name = "检查 API Key"
    found = {
        key: _mask_key(os.environ[key])
        for key in API_KEY_NAMES
        if os.environ.get(key)
    }

    if found:
        detail = ", ".join(f"{key}={value}" for key, value in found.items())
        return pass_result(
            name,
            "已检测到常见 API Key 环境变量。",
            detail=detail,
            data={"keys": list(found.keys())},
        )

    return warn_result(
        name,
        "没有检测到常见 API Key 环境变量。",
        "如果你使用 API Key 登录或调用模型，请设置 OPENAI_API_KEY 或对应服务的 API Key 环境变量。",
        data={"keys": []},
    )
