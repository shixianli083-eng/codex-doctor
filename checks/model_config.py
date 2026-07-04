import re

from utils.result import fail_result, pass_result, warn_result


MODEL_PATTERN = re.compile(r"^\s*model\s*=\s*['\"]([^'\"]+)['\"]", re.MULTILINE)


def _extract_model(content):
    match = MODEL_PATTERN.search(content or "")
    if match:
        return match.group(1).strip()
    return None


def _read_config_content(config_result):
    content = (config_result.data or {}).get("content")
    if not content:
        return None, None

    return content, _extract_model(content)


def check_agnes_model(config_result):
    name = "检查模型是否是 agnes-2.0"
    content, configured_model = _read_config_content(config_result)

    if not content:
        return warn_result(
            name,
            "无法读取配置内容，因此暂时不能判断是否使用 agnes-2.0。",
            "请先修复 config.toml 的存在性或读取权限问题。",
        )

    has_agnes = "agnes-2.0" in content

    if configured_model == "agnes-2.0":
        return pass_result(
            name,
            "当前 model 配置是 agnes-2.0。",
            "如果你的目标模型是 gpt-5.5，请手动检查并更新配置。",
            detail="model = agnes-2.0",
            data={"model": configured_model, "has_agnes": has_agnes},
        )

    if has_agnes:
        return warn_result(
            name,
            "配置文件中出现 agnes-2.0，但它不一定是当前生效的 model 字段。",
            "请手动确认 ~/.codex/config.toml 中实际生效的 model 配置。",
            data={"model": configured_model, "has_agnes": has_agnes},
        )

    return warn_result(
        name,
        "没有发现 agnes-2.0。",
        "如果你正在排查 agnes-2.0 相关问题，这通常表示当前配置不是该模型。",
        data={"model": configured_model, "has_agnes": has_agnes},
    )


def check_gpt55_model(config_result):
    name = "检查模型是否是 gpt-5.5"
    content, configured_model = _read_config_content(config_result)

    if not content:
        return warn_result(
            name,
            "无法读取配置内容，因此暂时不能判断是否使用 gpt-5.5。",
            "请先修复 config.toml 的存在性或读取权限问题。",
        )

    has_gpt55 = "gpt-5.5" in content

    if configured_model == "gpt-5.5":
        return pass_result(
            name,
            "当前 model 配置是 gpt-5.5。",
            detail="model = gpt-5.5",
            data={"model": configured_model, "has_gpt55": has_gpt55},
        )

    if has_gpt55:
        return warn_result(
            name,
            "配置文件中出现 gpt-5.5，但它不一定是当前生效的 model 字段。",
            "请手动确认 ~/.codex/config.toml 中实际生效的 model 配置。",
            data={"model": configured_model, "has_gpt55": has_gpt55},
        )

    return fail_result(
        name,
        "没有发现 gpt-5.5。",
        "如需使用 gpt-5.5，请手动检查 ~/.codex/config.toml 中的 model 配置。",
        data={"model": configured_model, "has_gpt55": has_gpt55},
    )
