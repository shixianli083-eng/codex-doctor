import shutil

from utils.result import fail_result, pass_result, warn_result
from utils.shell import run_command


def check_codex_command():
    name = "检查 codex 命令"
    codex_path = shutil.which("codex")

    if not codex_path:
        return fail_result(
            name,
            "没有在 PATH 中找到 codex 命令。",
            "请确认 Codex 已安装，并检查终端 PATH 配置。可以先尝试重新打开终端。",
        )

    version = run_command(["codex", "--version"])
    if not version["ok"]:
        return warn_result(
            name,
            "找到了 codex 命令，但运行 codex --version 失败。",
            "请尝试在终端手动运行 codex --version，查看是否有权限、安装或环境问题。",
            detail=version["stderr"] or version["stdout"],
        )

    detail = version["stdout"] or codex_path
    return pass_result(
        name,
        "codex 命令可用。",
        detail=detail,
        data={"path": codex_path},
    )

