import os

from utils.result import pass_result, warn_result


PROXY_ENV_KEYS = [
    "HTTP_PROXY",
    "HTTPS_PROXY",
    "ALL_PROXY",
    "NO_PROXY",
    "http_proxy",
    "https_proxy",
    "all_proxy",
    "no_proxy",
]


def _mask_value(value):
    if not value:
        return ""
    if len(value) <= 12:
        return "***"
    return value[:6] + "..." + value[-4:]


def check_proxy_env():
    name = "检查 VPN/代理环境变量"
    found = {
        key: _mask_value(os.environ[key])
        for key in PROXY_ENV_KEYS
        if os.environ.get(key)
    }

    if not found:
        return pass_result(
            name,
            "没有检测到常见代理环境变量。",
            "如果仍然有网络问题，请继续检查系统 VPN 或代理软件设置。",
            data={"proxy_env": found},
        )

    detail = ", ".join(f"{key}={value}" for key, value in found.items())
    return warn_result(
        name,
        "检测到代理相关环境变量。",
        "如果 Codex 网络异常，可以临时关闭代理或检查代理规则后重试。",
        detail=detail,
        data={"proxy_env": found},
    )

