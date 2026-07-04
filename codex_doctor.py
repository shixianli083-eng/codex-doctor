#!/usr/bin/env python3

import argparse
from pathlib import Path

from checks.api_key import check_api_keys
from checks.app_detection import check_chatgpt_desktop, check_claude_code
from checks.codex_command import check_codex_command
from checks.config_file import check_config_file
from checks.local_port import check_local_port
from checks.model_config import check_agnes_model, check_gpt55_model
from checks.proxy_env import check_proxy_env
from report.html_report import write_html_report
from report.zh_report import render_report
from utils.terminal import run_with_progress


def run_checks(show_progress=True):
    config_result = run_with_progress(
        "检查 ~/.codex/config.toml",
        check_config_file,
        animate=show_progress,
    )

    return [
        run_with_progress("检查 ChatGPT Desktop", check_chatgpt_desktop, animate=show_progress),
        run_with_progress("检查 codex 命令", check_codex_command, animate=show_progress),
        run_with_progress("检查 Claude Code", check_claude_code, animate=show_progress),
        run_with_progress("检查 API Key", check_api_keys, animate=show_progress),
        config_result,
        run_with_progress(
            "检查模型 agnes-2.0",
            lambda: check_agnes_model(config_result),
            animate=show_progress,
        ),
        run_with_progress(
            "检查模型 gpt-5.5",
            lambda: check_gpt55_model(config_result),
            animate=show_progress,
        ),
        run_with_progress("检查本地端口", check_local_port, animate=show_progress),
        run_with_progress("检查代理环境变量", check_proxy_env, animate=show_progress),
    ]


def parse_args():
    parser = argparse.ArgumentParser(
        prog="codex-doctor",
        description="面向 macOS 新手的 Codex 命令行诊断工具。",
    )
    parser.add_argument("--fix", action="store_true", help="自动修复常见问题，修改前会备份。")
    parser.add_argument(
        "--html-report",
        default="codex-doctor-report.html",
        help="HTML 诊断报告输出路径，默认 codex-doctor-report.html。",
    )
    parser.add_argument("--no-html", action="store_true", help="不生成 HTML 诊断报告。")
    parser.add_argument("--no-color", action="store_true", help="关闭彩色输出。")
    parser.add_argument("--no-progress", action="store_true", help="关闭检测进度动画。")
    return parser.parse_args()


def main():
    args = parse_args()

    if args.fix:
        from fixes.auto_fix import run_fixes

        fix_results = run_with_progress(
            "执行自动修复",
            run_fixes,
            animate=not args.no_progress,
        )
        print(render_report(fix_results, use_color=not args.no_color))
        print()

    results = run_checks(show_progress=not args.no_progress)
    print(render_report(results, use_color=not args.no_color))

    if not args.no_html:
        report_path = write_html_report(results, Path(args.html_report))
        print(f"\nHTML 诊断报告已生成：{report_path}")


if __name__ == "__main__":
    main()
