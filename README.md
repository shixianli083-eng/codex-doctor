# Codex Doctor

Codex Doctor 是一个面向 macOS 用户的 Codex / AI 开发环境诊断工具。它用彩色命令行报告和 HTML 报告帮助普通用户快速发现常见问题，并在安全边界内提供 `--fix` 自动修复。

![Codex Doctor demo](docs/assets/demo.gif)

> GIF 演示位置：`docs/assets/demo.gif`
>
> 发布到 GitHub 前，可以把终端录屏转换成 GIF 后放到这个路径，README 会自动显示。

## Highlights

- 彩色中文 CLI 输出
- 健康评分、耗时统计和修复建议
- 自动生成 HTML 诊断报告
- 检测 ChatGPT Desktop
- 检测 Codex CLI
- 检测 Claude Code
- 检测常见 API Key 环境变量
- 检测 `~/.codex/config.toml`
- 检测模型配置是否为 `gpt-5.5`
- 检测本地端口 `127.0.0.1:57321`
- 检测 VPN / 代理环境变量
- `--fix` 自动修复常见配置和缓存问题
- 可打包成 macOS 可执行文件

## Installation

### 方式一：直接运行源码

```bash
git clone https://github.com/YOUR_NAME/codex-doctor.git
cd codex-doctor
python3 codex_doctor.py
```

Codex Doctor 只使用 Python 标准库，不需要安装第三方依赖。

### 方式二：使用启动器

```bash
chmod +x codex-doctor
./codex-doctor
```

### 方式三：使用 macOS 可执行文件

从 GitHub Releases 下载 `codex-doctor-macos` 后运行：

```bash
chmod +x codex-doctor-macos
./codex-doctor-macos
```

如果 macOS 提示来自未知开发者，可以在“系统设置 -> 隐私与安全性”中允许打开，或在终端中执行：

```bash
xattr -d com.apple.quarantine ./codex-doctor-macos
```

## Usage

普通诊断：

```bash
python3 codex_doctor.py
```

自动修复：

```bash
python3 codex_doctor.py --fix
```

指定 HTML 报告路径：

```bash
python3 codex_doctor.py --html-report ~/Desktop/codex-doctor-report.html
```

不生成 HTML 报告：

```bash
python3 codex_doctor.py --no-html
```

关闭颜色和进度：

```bash
python3 codex_doctor.py --no-color --no-progress
```

查看帮助：

```bash
python3 codex_doctor.py --help
```

## Example

```text
Codex Doctor 诊断报告
专业版体验报告
────────────────────────────────────────────────────────────────────
生成时间  2026-07-04 23:04:30
总耗时    46ms
健康评分  76/100  ████████░░  可用
检查总览  ✅ 4 正常   ⚠️ 4 注意   ❌ 1 异常
────────────────────────────────────────────────────────────────────

检查结果

01. ⚠️ 检查 ChatGPT Desktop [需要注意] 0ms
    没有在常见位置检测到 ChatGPT Desktop。

02. ✅ 检查 codex 命令 [正常] 40ms
    codex 命令可用。
```

## HTML Report

默认会在当前目录生成：

```text
codex-doctor-report.html
```

HTML 报告适合保存、分享给协助排查的人，或作为本机环境快照。

## Auto Fix

`--fix` 会在修改前自动备份，然后尝试：

- 创建缺失的 `~/.codex/config.toml`
- 将 `model` 配置修正为 `gpt-5.5`
- 将常见缓存目录移动到备份区
- 提示用户重启 Codex
- 对 ChatGPT Desktop、Claude Code、API Key 给出安全修复引导

安全原则：

- 不直接删除文件
- 修改前自动备份
- 缓存只移动到备份区
- 不自动下载第三方应用
- 不生成、保存或猜测 API Key
- 不更改系统 VPN 或代理设置

## Build

打包成 macOS 可执行文件：

```bash
python3 -m zipapp . -p "/usr/bin/env python3" -o codex-doctor-macos
chmod +x codex-doctor-macos
```

运行：

```bash
./codex-doctor-macos
./codex-doctor-macos --fix
```

## Deploy to Vercel

Codex Doctor includes a lightweight web page for Vercel deployments.

Vercel uses its current zero-configuration defaults:

- `public/index.html` is served at `/`
- `api/health.py` is served as `/api/health`
- No custom `vercel.json` routing is required

Deploy from the GitHub repository:

1. Open Vercel and choose **Add New Project**.
2. Import `shixianli083/codex-doctor`.
3. Keep the project root as the repository root.
4. Use the default framework settings.
5. Click **Deploy**.

After deployment:

- `/` should render the Codex Doctor web page.
- `/api/health` should return a JSON health response.

If Vercel shows `404 NOT_FOUND`, redeploy after confirming the project root is the repository root and that `public/index.html` exists.

## Development

运行测试：

```bash
python3 -m unittest discover tests
```

推荐开源前检查：

```bash
python3 -m unittest discover tests
python3 codex_doctor.py --no-progress --no-color --no-html
```

## FAQ

### Codex Doctor 会修改我的文件吗？

普通诊断模式不会修改文件。只有显式使用 `--fix` 时，工具才会创建或修改配置，并且会先备份。

### `--fix` 会删除缓存吗？

不会直接删除。它会把常见缓存目录移动到备份区，确认没有问题后可以由用户手动清理。

### 为什么提示 ChatGPT Desktop 未安装？

工具只检查常见安装位置：`/Applications/ChatGPT.app` 和 `~/Applications/ChatGPT.app`。如果你安装在其他位置，可能会被报告为未检测到。

### 为什么提示没有 API Key？

工具只检测当前终端环境中的常见变量，例如 `OPENAI_API_KEY`、`ANTHROPIC_API_KEY` 和 `CODEX_API_KEY`。如果你通过其他方式登录，这个提示不一定代表无法使用 Codex。

### 为什么 `127.0.0.1:57321` 显示异常？

这说明运行诊断时该本地端口没有监听。可能是相关本地服务没有启动，也可能是你当前使用的 Codex 版本不需要这个端口。

### HTML 报告里会泄露 API Key 吗？

不会。检测到的 API Key 会被遮罩，只显示前后少量字符。

### 支持 Windows 或 Linux 吗？

当前目标平台是 macOS。部分检查在其他系统上也能运行，但路径和应用检测逻辑主要为 macOS 设计。

## Contributing

欢迎提交 Issue 和 Pull Request。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## License

[MIT](LICENSE)
