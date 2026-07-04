import shutil
from pathlib import Path

from utils.result import fail_result, pass_result, warn_result
from utils.shell import run_command


CHATGPT_APP_PATHS = [
    Path("/Applications/ChatGPT.app"),
    Path.home() / "Applications" / "ChatGPT.app",
]


def check_chatgpt_desktop():
    name = "检查 ChatGPT Desktop"
    found = [path for path in CHATGPT_APP_PATHS if path.exists()]

    if found:
        return pass_result(
            name,
            "已检测到 ChatGPT Desktop。",
            detail=str(found[0]),
            data={"path": str(found[0])},
        )

    return warn_result(
        name,
        "没有在常见位置检测到 ChatGPT Desktop。",
        "如果你需要桌面端联动，请先安装 ChatGPT Desktop，或确认它是否安装在自定义位置。",
        detail=", ".join(str(path) for path in CHATGPT_APP_PATHS),
        data={"path": None},
    )


def check_claude_code():
    name = "检查 Claude Code"
    claude_path = shutil.which("claude")

    if not claude_path:
        return warn_result(
            name,
            "没有在 PATH 中找到 claude 命令。",
            "如果你需要 Claude Code，请先安装它，并确认 claude 命令可以在终端运行。",
        )

    version = run_command(["claude", "--version"], timeout=5)
    if not version["ok"]:
        return warn_result(
            name,
            "找到了 claude 命令，但运行 claude --version 失败。",
            "请在终端手动运行 claude --version，检查安装状态或权限。",
            detail=version["stderr"] or version["stdout"] or claude_path,
            data={"path": claude_path},
        )

    return pass_result(
        name,
        "Claude Code 命令可用。",
        detail=version["stdout"] or claude_path,
        data={"path": claude_path},
    )
