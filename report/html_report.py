from datetime import datetime
from html import escape
from pathlib import Path

from report.zh_report import calculate_health_score


STATUS_LABEL = {
    "pass": "正常",
    "warn": "需要注意",
    "fail": "异常",
}

STATUS_ICON = {
    "pass": "✅",
    "warn": "⚠️",
    "fail": "❌",
}


def _format_elapsed(ms):
    if ms is None:
        return "-"
    if ms >= 1000:
        return f"{ms / 1000:.2f}s"
    return f"{ms:.0f}ms"


def _score_label(score):
    if score >= 90:
        return "优秀"
    if score >= 70:
        return "可用"
    if score >= 50:
        return "需要处理"
    return "风险较高"


def _collect_suggestions(results):
    suggestions = []
    seen = set()
    for result in results:
        if result.status == "pass" or not result.suggestion:
            continue
        if result.suggestion in seen:
            continue
        seen.add(result.suggestion)
        suggestions.append(result.suggestion)
    return suggestions


def render_html_report(results):
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    health_score = calculate_health_score(results)
    total_elapsed_ms = sum(result.elapsed_ms or 0 for result in results)
    pass_count = sum(1 for result in results if result.status == "pass")
    warn_count = sum(1 for result in results if result.status == "warn")
    fail_count = sum(1 for result in results if result.status == "fail")
    suggestions = _collect_suggestions(results)

    cards = []
    for index, result in enumerate(results, start=1):
        detail = ""
        if result.detail:
            detail = f'<p class="detail">详情：{escape(str(result.detail))}</p>'
        cards.append(
            f"""
            <article class="check {escape(result.status)}">
              <div class="check-head">
                <span class="index">{index:02d}</span>
                <span class="icon">{STATUS_ICON.get(result.status, "•")}</span>
                <h3>{escape(result.name)}</h3>
                <span class="badge">{STATUS_LABEL.get(result.status, result.status)}</span>
                <span class="time">{_format_elapsed(result.elapsed_ms)}</span>
              </div>
              <p>{escape(result.message)}</p>
              {detail}
            </article>
            """
        )

    if suggestions:
        suggestion_items = "\n".join(f"<li>{escape(item)}</li>" for item in suggestions)
    else:
        suggestion_items = "<li>当前没有必须处理的修复建议。可以保留这份报告作为健康基线。</li>"

    return f"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Codex Doctor 诊断报告</title>
  <style>
    :root {{
      color-scheme: light;
      --bg: #f6f7fb;
      --panel: #ffffff;
      --text: #18202f;
      --muted: #637083;
      --line: #dfe4ec;
      --green: #137333;
      --yellow: #a86400;
      --red: #b3261e;
      --blue: #2457c5;
      --shadow: 0 18px 45px rgba(24, 32, 47, 0.10);
    }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      background: var(--bg);
      color: var(--text);
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      line-height: 1.5;
    }}
    main {{ max-width: 1080px; margin: 0 auto; padding: 48px 24px; }}
    .hero {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 28px;
      box-shadow: var(--shadow);
    }}
    .logo {{
      margin: 0 0 18px;
      color: var(--blue);
      font: 700 13px ui-monospace, SFMono-Regular, Menlo, monospace;
      white-space: pre;
      overflow-x: auto;
    }}
    h1 {{ margin: 0; font-size: 32px; letter-spacing: 0; }}
    .subtitle {{ color: var(--muted); margin: 6px 0 0; }}
    .summary {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
      margin-top: 24px;
    }}
    .metric {{
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 16px;
      background: #fbfcff;
    }}
    .metric span {{ display: block; color: var(--muted); font-size: 13px; }}
    .metric strong {{ display: block; margin-top: 4px; font-size: 24px; }}
    .scorebar {{ height: 10px; border-radius: 999px; background: #e8edf5; overflow: hidden; margin-top: 10px; }}
    .scorebar div {{ height: 100%; width: {health_score}%; background: var(--blue); }}
    section {{ margin-top: 28px; }}
    h2 {{ font-size: 20px; margin: 0 0 12px; }}
    .check {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-left-width: 6px;
      border-radius: 8px;
      padding: 18px;
      margin-bottom: 12px;
    }}
    .check.pass {{ border-left-color: var(--green); }}
    .check.warn {{ border-left-color: var(--yellow); }}
    .check.fail {{ border-left-color: var(--red); }}
    .check-head {{
      display: grid;
      grid-template-columns: auto auto 1fr auto auto;
      align-items: center;
      gap: 10px;
    }}
    .index, .time {{ color: var(--muted); font-family: ui-monospace, SFMono-Regular, Menlo, monospace; font-size: 13px; }}
    .check h3 {{ margin: 0; font-size: 16px; }}
    .badge {{
      border: 1px solid var(--line);
      border-radius: 999px;
      padding: 3px 10px;
      font-size: 13px;
      color: var(--muted);
    }}
    .detail {{ color: var(--muted); }}
    .suggestions, .notice {{
      background: var(--panel);
      border: 1px solid var(--line);
      border-radius: 8px;
      padding: 18px 22px;
    }}
    li {{ margin: 8px 0; }}
    @media (max-width: 760px) {{
      main {{ padding: 28px 14px; }}
      .summary {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
      .check-head {{ grid-template-columns: auto auto 1fr; }}
      .badge, .time {{ grid-column: 3; justify-self: start; }}
    }}
  </style>
</head>
<body>
  <main>
    <div class="hero">
      <pre class="logo">   ______          __              ____             __
  / ____/___  ____/ /__  _  __    / __ \\____  _____/ /_____  _____
 / /   / __ \\/ __  / _ \\| |/_/   / / / / __ \\/ ___/ __/ __ \\/ ___/
/ /___/ /_/ / /_/ /  __/&gt;  &lt;    / /_/ / /_/ / /__/ /_/ /_/ / /
\\____/\\____/\\__,_/\\___/_/|_|   /_____/\\____/\\___/\\__/\\____/_/</pre>
      <h1>Codex Doctor 诊断报告</h1>
      <p class="subtitle">生成时间：{escape(generated_at)} · 总耗时：{_format_elapsed(total_elapsed_ms)}</p>
      <div class="summary">
        <div class="metric"><span>健康评分</span><strong>{health_score}/100</strong><div class="scorebar"><div></div></div></div>
        <div class="metric"><span>状态</span><strong>{escape(_score_label(health_score))}</strong></div>
        <div class="metric"><span>正常</span><strong>✅ {pass_count}</strong></div>
        <div class="metric"><span>注意 / 异常</span><strong>⚠️ {warn_count} / ❌ {fail_count}</strong></div>
      </div>
    </div>

    <section>
      <h2>检查结果</h2>
      {"".join(cards)}
    </section>

    <section>
      <h2>修复建议</h2>
      <ol class="suggestions">{suggestion_items}</ol>
    </section>

    <section>
      <h2>安全声明</h2>
      <div class="notice">普通检查模式不会修改文件。使用 --fix 时，会先备份，再创建或修改配置，并只移动缓存到备份区，不直接删除。</div>
    </section>
  </main>
</body>
</html>
"""


def write_html_report(results, path):
    output_path = Path(path).expanduser()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(render_html_report(results), encoding="utf-8")
    return output_path.resolve()
