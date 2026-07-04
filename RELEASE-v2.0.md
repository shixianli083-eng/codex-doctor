# Codex Doctor v2.0

Codex Doctor v2.0 是面向普通 macOS 用户的可分发版本，目标是让别人下载后即可运行诊断、生成报告，并在安全边界内自动修复常见问题。

## Highlights

- 彩色中文 CLI 报告
- ASCII Logo、健康评分、耗时统计
- `--fix` 自动修复模式
- 自动备份后修复配置文件和缓存问题
- 自动检测 ChatGPT Desktop
- 自动检测 Codex CLI
- 自动检测 Claude Code
- 自动检测常见 API Key 环境变量
- 自动检测模型配置是否为 `gpt-5.5`
- 自动生成 HTML 诊断报告
- macOS 可执行文件 `codex-doctor-macos`

## Safety

- 不直接删除文件
- 不自动下载第三方应用
- 不生成、保存或猜测 API Key
- 修改配置前自动备份
- 缓存目录只移动到备份区

## Release Assets

- `codex-doctor-v2.0.tar.gz`
- `codex-doctor-macos`
- `RELEASE-v2.0.md`
