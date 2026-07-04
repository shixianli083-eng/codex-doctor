from datetime import datetime

from utils.terminal import colorize


LOGO = r"""
   ______          __              ____             __
  / ____/___  ____/ /__  _  __    / __ \____  _____/ /_____  _____
 / /   / __ \/ __  / _ \| |/_/   / / / / __ \/ ___/ __/ __ \/ ___/
/ /___/ /_/ / /_/ /  __/>  <    / /_/ / /_/ / /__/ /_/ /_/ / /
\____/\____/\__,_/\___/_/|_|   /_____/\____/\___/\__/\____/_/
"""

STATUS_ICON = {
    "pass": "✅",
    "warn": "⚠️",
    "fail": "❌",
}

STATUS_LABEL = {
    "pass": "正常",
    "warn": "需要注意",
    "fail": "异常",
}

STATUS_COLOR = {
    "pass": "green",
    "warn": "yellow",
    "fail": "red",
}

STATUS_SCORE = {
    "pass": 100,
    "warn": 70,
    "fail": 0,
}


def calculate_health_score(results):
    if not results:
        return 0
    total = sum(STATUS_SCORE.get(result.status, 0) for result in results)
    return round(total / len(results))


def _score_color(score):
    if score >= 90:
        return "green"
    if score >= 70:
        return "yellow"
    return "red"


def _score_label(score):
    if score >= 90:
        return "优秀"
    if score >= 70:
        return "可用"
    if score >= 50:
        return "需要处理"
    return "风险较高"


def _score_bar(score, use_color=True):
    filled = round(score / 10)
    empty = 10 - filled
    bar = "█" * filled + "░" * empty
    return colorize(bar, _score_color(score), use_color)


def _format_elapsed(ms):
    if ms is None:
        return "-"
    if ms >= 1000:
        return f"{ms / 1000:.2f}s"
    return f"{ms:.0f}ms"


def _render_logo(use_color=True):
    return colorize(LOGO.strip("\n"), "cyan", use_color)


def _render_result(result, index, use_color=True):
    icon = STATUS_ICON.get(result.status, "•")
    label = STATUS_LABEL.get(result.status, result.status)
    color = STATUS_COLOR.get(result.status, "gray")
    headline = f"{index:02d}. {icon} {result.name}"
    badge = colorize(f"[{label}]", color, use_color)
    elapsed = colorize(_format_elapsed(result.elapsed_ms), "gray", use_color)

    lines = [
        f"{colorize(headline, color, use_color)} {badge} {elapsed}",
        f"    {result.message}",
    ]

    if result.detail:
        lines.append(colorize(f"    详情：{result.detail}", "gray", use_color))

    return "\n".join(lines)


def _render_suggestions(results, use_color=True):
    suggestions = []
    seen = set()

    for result in results:
        if result.status == "pass" or not result.suggestion:
            continue
        if result.suggestion in seen:
            continue
        seen.add(result.suggestion)
        suggestions.append(result.suggestion)

    lines = [colorize("修复建议", "bold", use_color)]
    if not suggestions:
        lines.append("  当前没有必须处理的修复建议。可以保留这份报告作为健康基线。")
        return lines

    for index, suggestion in enumerate(suggestions, start=1):
        lines.append(f"  {index}. {suggestion}")
    return lines


def render_report(results, use_color=True):
    fail_count = sum(1 for result in results if result.status == "fail")
    warn_count = sum(1 for result in results if result.status == "warn")
    pass_count = sum(1 for result in results if result.status == "pass")
    health_score = calculate_health_score(results)
    total_elapsed_ms = sum(result.elapsed_ms or 0 for result in results)
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    score = colorize(f"{health_score}/100", _score_color(health_score), use_color)
    score_label = colorize(_score_label(health_score), _score_color(health_score), use_color)

    lines = [
        _render_logo(use_color),
        "",
        colorize("Codex Doctor 诊断报告", "bold", use_color),
        colorize("专业版体验报告", "gray", use_color),
        "─" * 68,
        f"生成时间  {generated_at}",
        f"总耗时    {_format_elapsed(total_elapsed_ms)}",
        f"健康评分  {score}  {_score_bar(health_score, use_color)}  {score_label}",
        f"检查总览  ✅ {pass_count} 正常   ⚠️ {warn_count} 注意   ❌ {fail_count} 异常",
        "─" * 68,
        "",
        colorize("检查结果", "bold", use_color),
    ]

    for index, result in enumerate(results, start=1):
        lines.append("")
        lines.append(_render_result(result, index, use_color))

    lines.extend(["", "─" * 68, ""])
    lines.extend(_render_suggestions(results, use_color))

    lines.extend(
        [
            "",
            colorize("安全声明", "bold", use_color),
            "  普通检查模式不会修改文件。使用 --fix 时，会先备份，再创建或修改配置，并只移动缓存到备份区，不直接删除。",
        ]
    )

    return "\n".join(lines)
