import re
import shutil
from datetime import datetime

from utils.paths import backup_root_path, codex_config_path, codex_home_path
from utils.result import pass_result, warn_result


MODEL_PATTERN = re.compile(r"^\s*model\s*=\s*['\"][^'\"]+['\"]", re.MULTILINE)
TARGET_MODEL_LINE = 'model = "gpt-5.5"'
CACHE_DIR_NAMES = ["cache", "caches", "tmp"]


def _backup_dir():
    stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = backup_root_path() / f"codex-doctor-{stamp}"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _backup_file(path, backup_dir):
    if path.exists() and path.is_file():
        target = backup_dir / path.name
        shutil.copy2(path, target)
        return target
    return None


def _fix_config():
    name = "自动修复 GPT 模型配置和配置文件缺失"
    path = codex_config_path()
    backup_dir = _backup_dir()
    path.parent.mkdir(parents=True, exist_ok=True)
    backup_path = _backup_file(path, backup_dir)

    if not path.exists():
        path.write_text(
            "# Created by Codex Doctor.\n"
            "# Backup directory: {}\n"
            "{}\n".format(backup_dir, TARGET_MODEL_LINE),
            encoding="utf-8",
        )
        return pass_result(
            name,
            "已创建缺失的 config.toml，并设置 model 为 gpt-5.5。",
            "请重启 Codex 后重新运行诊断。",
            detail=str(path),
        )

    content = path.read_text(encoding="utf-8")
    if MODEL_PATTERN.search(content):
        updated = MODEL_PATTERN.sub(TARGET_MODEL_LINE, content, count=1)
    else:
        separator = "" if content.endswith("\n") else "\n"
        updated = content + separator + TARGET_MODEL_LINE + "\n"

    if updated == content:
        return pass_result(
            name,
            "config.toml 已经使用 gpt-5.5，无需修改。",
            "请重启 Codex 后确认配置已经生效。",
            detail=f"备份位置：{backup_path}" if backup_path else None,
        )

    path.write_text(updated, encoding="utf-8")
    return pass_result(
        name,
        "已将 model 配置更新为 gpt-5.5。",
        "请重启 Codex 后重新运行诊断。",
        detail=f"备份位置：{backup_path}" if backup_path else str(path),
    )


def _fix_caches():
    name = "自动修复常见缓存问题"
    home = codex_home_path()
    backup_dir = _backup_dir()
    moved = []

    for dirname in CACHE_DIR_NAMES:
        candidate = home / dirname
        if not candidate.exists():
            continue

        target = backup_dir / dirname
        shutil.move(str(candidate), str(target))
        moved.append(f"{candidate} -> {target}")

    if not moved:
        return pass_result(
            name,
            "没有发现需要处理的常见缓存目录。",
            "如果问题仍然存在，请重启 Codex 后重新运行诊断。",
        )

    return pass_result(
        name,
        "已将常见缓存目录移动到备份区，没有直接删除。",
        "请重启 Codex。若确认无误，可以稍后手动清理备份目录。",
        detail="；".join(moved),
    )


def _restart_hint():
    return warn_result(
        "提示用户重启 Codex",
        "自动修复已完成，Codex 需要重启后才可能读取新配置。",
        "请完全退出 Codex，然后重新打开，再运行 codex-doctor 检查。",
    )


def _external_tool_hints():
    return [
        warn_result(
            "提示安装 ChatGPT Desktop",
            "ChatGPT Desktop 需要用户手动安装，本工具不会代替用户安装应用。",
            "如果诊断报告提示未检测到 ChatGPT Desktop，请从官方渠道安装后重新运行 codex-doctor。",
        ),
        warn_result(
            "提示安装 Claude Code",
            "Claude Code 需要用户手动安装并配置 PATH，本工具不会自动下载或安装。",
            "如果你需要 Claude Code，请安装后确认 claude --version 可以运行。",
        ),
        warn_result(
            "提示配置 API Key",
            "API Key 属于敏感凭据，本工具不会自动生成、保存或猜测 API Key。",
            "如果你使用 API Key，请手动设置 OPENAI_API_KEY、ANTHROPIC_API_KEY 或对应服务的环境变量。",
        ),
    ]


def run_fixes():
    results = []

    try:
        results.append(_fix_config())
    except OSError as error:
        results.append(
            warn_result(
                "自动修复 GPT 模型配置和配置文件缺失",
                "修复配置文件时遇到系统错误。",
                "请检查 ~/.codex 目录权限，或手动备份后修改 config.toml。",
                detail=str(error),
            )
        )

    try:
        results.append(_fix_caches())
    except OSError as error:
        results.append(
            warn_result(
                "自动修复常见缓存问题",
                "移动缓存目录时遇到系统错误。",
                "请手动检查 ~/.codex 下的 cache、caches、tmp 目录。",
                detail=str(error),
            )
        )

    results.extend(_external_tool_hints())
    results.append(_restart_hint())
    return results
