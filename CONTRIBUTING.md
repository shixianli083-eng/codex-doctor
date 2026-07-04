# Contributing

感谢你愿意参与 Codex Doctor。

## 开发原则

- 面向普通用户，而不是只面向程序员
- 默认只诊断，不修改文件
- 所有自动修复都必须先备份
- 不保存、不生成、不打印完整 API Key
- 不自动下载第三方应用
- 文案优先使用清楚的中文

## 本地开发

```bash
git clone https://github.com/YOUR_NAME/codex-doctor.git
cd codex-doctor
python3 -m unittest discover tests
python3 codex_doctor.py --no-progress --no-color --no-html
```

## 提交 Pull Request 前

请确认：

- 测试通过
- 没有提交 `__pycache__`、`.DS_Store`、临时 HTML 报告或本地备份
- 新增检查项有清楚的中文提示和修复建议
- 涉及 `--fix` 的改动包含备份逻辑
- README 或 FAQ 已同步更新

## Issue 建议格式

```text
系统版本：
Codex Doctor 版本：
运行命令：
实际输出：
期望结果：
是否使用 --fix：
```

## 安全问题

如果你发现可能泄露用户凭据、误删文件或错误修改配置的问题，请在 Issue 中标记 `security`，并尽量提供复现步骤。
