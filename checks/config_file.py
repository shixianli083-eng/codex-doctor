from utils.paths import codex_config_path
from utils.result import fail_result, pass_result, warn_result


def check_config_file():
    name = "检查 ~/.codex/config.toml"
    path = codex_config_path()

    if not path.exists():
        return fail_result(
            name,
            "没有找到 ~/.codex/config.toml。",
            "请先完成 Codex 初始化或登录流程，再重新运行本工具。",
            detail=str(path),
            data={"path": str(path), "content": None},
        )

    if not path.is_file():
        return fail_result(
            name,
            "~/.codex/config.toml 存在，但不是普通文件。",
            "请手动检查该路径。为安全起见，本工具不会自动修改或删除它。",
            detail=str(path),
            data={"path": str(path), "content": None},
        )

    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return warn_result(
            name,
            "config.toml 存在，但不是有效的 UTF-8 文本。",
            "请手动检查文件编码或重新生成配置文件。本工具不会自动覆盖它。",
            detail=str(path),
            data={"path": str(path), "content": None},
        )
    except OSError as error:
        return fail_result(
            name,
            "config.toml 存在，但当前用户无法读取。",
            "请检查文件权限，确认当前终端用户可以读取该文件。",
            detail=str(error),
            data={"path": str(path), "content": None},
        )

    return pass_result(
        name,
        "config.toml 存在并且可以读取。",
        detail=str(path),
        data={"path": str(path), "content": content},
    )

