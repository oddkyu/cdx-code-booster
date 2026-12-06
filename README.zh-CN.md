# CDX Code Booster (`cdx-code-booster` v1.5.0)

[English](README.md) | [한국어](README.ko.md) | [日本語](README.ja.md) | **简体中文**

> **别再把 AI 编程额度浪费在整文件读取（1,000+ 行）、冗长 CI 报错日志和跨 IDE 重复交接上。**  
> **100% 本地运行的 AST 智能代码切片、跨文件调用链锚点（CoT Anchor）、多语言日志瘦身与 5 大 IDE 共享记忆 MCP 服务器。**

[![PyPI](https://img.shields.io/pypi/v/cdx-code-booster.svg)](https://pypi.org/project/cdx-code-booster/)
[![Python](https://img.shields.io/badge/Python-3.10%E2%80%933.13-3776AB.svg?logo=python&logoColor=white)](https://pypi.org/project/cdx-code-booster/)
[![Platforms](https://img.shields.io/badge/OS-macOS%20%7C%20Linux%20%7C%20Windows-0F172A.svg)](https://cdxengine.com/booster_en.html)
[![IDEs](https://img.shields.io/badge/MCP-Claude%20Code%20%7C%20Cursor%20%7C%20VS%20Code%20%7C%20Codex%20%7C%20Antigravity-2563EB.svg)](https://cdxengine.com/booster_en.html)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20Local%20%C2%B7%20Zero%20Telemetry-059669.svg)](SECURITY.md)
[![oddkyu/cdx-code-booster MCP server](https://glama.ai/mcp/servers/oddkyu/cdx-code-booster/badges/score.svg)](https://glama.ai/mcp/servers/oddkyu/cdx-code-booster)
[![CDX Code Booster MCP on mcprush](https://mcprush.com/badge/cdx-code-booster-mcp/score.svg)](https://mcprush.com/to/cdx-code-booster-mcp?ref=badge)

![CDX Code Booster Payload Comparison](assets/booster_terminal_demo.svg)

---

## Open-Core 架构（MIT 开源 MCP 服务器 + 可选原生 Pro 引擎）

本仓库内置 **100% 独立、零外部依赖的 MIT 开源 MCP JSON-RPC 2.0 服务器**（[`src/cdx_code_booster_mcp/`](src/cdx_code_booster_mcp/)）以及开箱即用的 [`Dockerfile`](Dockerfile)：

- **社区开源版（MIT，本仓库内置）：** 仅依赖 Python 3.10+ 标准库即可独立运行，**无状态、纯只读（零磁盘写入、零网络上报）**（`pip install .` 或 `docker build -t cdx-code-booster-mcp .`），完整提供 `cdx_smart_file_read`（Python AST 与正则符号切片）与 `cdx_slim_log`（重复日志去重 + 真实报错行置顶）。
- **原生 Pro 加速版（`pip install cdx-code-booster`）：** 预编译原生二进制包自动接入同一 MCP 接口，解锁 **跨 5 大 IDE 持久化共享记忆 `cdx_agent_memory`（自动去重压缩与 `obsolete` 踩坑隔离）**、跨文件 `[CDX CoT Anchor]` 调用图以及更高压缩率（`65%–96%`）。

### 从本仓库直接运行开源版 MCP 服务器
```bash
pip install .
cdx-code-booster-mcp
```

---

## 10 秒安装原生 Pro 版（免 API Key · 免注册 · 30 天全功能试用）

### macOS（Apple Silicon / Intel）与 Linux（推荐使用 `uv` 或 `pipx`）
```bash
uv tool install cdx-code-booster && cdx-code-booster --install
```
*（或使用 `pipx`：`pipx install cdx-code-booster && cdx-code-booster --install`）*

### Windows / 已激活的 Python 虚拟环境（`pip`）
```bash
pip install cdx-code-booster && cdx-code-booster --install
```

执行 `cdx-code-booster --install` 后，会自动在 **Claude Code、Cursor、VS Code（GitHub Copilot）、OpenAI Codex CLI 和 Google Antigravity** 中一键注册精简 MCP 服务器与自动省额规则。

---

## 为什么开发者都在装 CDX Code Booster

| 日常 AI 编程痛点（使用前） | 使用 `cdx-code-booster` v1.5.0（使用后） |
| :--- | :--- |
| **1. 整文件读取狂烧额度：** 每次读入 600–1,500 行 `.py`/`.tsx` 文件，外加 2–3 轮 `grep` 查找引用行号。 | **`cdx_smart_file_read`（输入 Token 减少 65%–96%）：** `<30ms` 内提取 AST 符号地图、精准切片及文件内/跨文件 `Calls`/`Callers`（`file:Lstart-Lend`）。 |
| **2. 500 行 CI 报错噪音：** 冗长的 `pytest`/`vitest`/`tsc` 进度条和 `node_modules`/`site-packages` 堆栈淹没真正 Bug。 | **`cdx_slim_log`（日志 Token 减少 70%–96%）：** 折叠重复进度行，将**当前项目源码的精准报错 `file:line`**直接置顶到第 1 行。 |
| **3. 5 小时限额与跨 IDE 失忆：** 从 Claude Code 切到 Cursor/Codex 时必须重新交代上下文，还容易重复踩回滚过的坑。 | **`cdx_agent_memory`（本地 SQLite WAL 记忆库）：** 自动整理历史变更并输出精简 Top-9 交接摘要，隔离 `obsolete` 废弃方案，5 大 IDE 无缝接力。 |

---

## 5 秒在本机亲自复现基准测试

无需轻信宣传数字，直接运行仓库自带的可复现基准脚本：

```bash
python examples/reproduce_benchmark.py
```

本机实测示例（Python 3.13，455 行 TypeScript 模块 + 495 行 CI 失败日志）：
```text
==============================================================================
CDX Code Booster — Local Reproducible Benchmark Results
==============================================================================
[1] cdx_smart_file_read : 3,913 -> 1,216 tokens (-68.9% saved | 50.97 ms)
[2] cdx_slim_log        : 9,771 -> 244 tokens (-97.5% saved | 24.35 ms)
[3] cdx_agent_memory    : 1 active note(s) recalled, 1 stale/reverted filtered (45.76 ms)
==============================================================================
```

---

## 语言支持、隐私与授权说明

- **支持的 AST 语言：** Python（`ast`）、TypeScript / JavaScript / React（`.ts`、`.tsx`、`.jsx` hooks、`memo(forwardRef)`、内部 `useCallback`、JSX `<Component />` 调用图）、Go、Rust、C/C++、Java，并自带二进制/压缩混淆文件保护。
- **100% 本地运行：** 提供 macOS（`arm64` / `x86_64`）、Linux（`x86_64` / `aarch64`）与 Windows（`amd64`）预编译原生包（Python `3.10`–`3.13`）。源代码与日志绝不离开本机，零遥测（[SECURITY.md](SECURITY.md)）。
- **零中断授权机制：**
  - **30 天全功能试用（`$0`）：** 安装即用，无需信用卡、账号或 API Key。
  - **永久安全回退（`$0`）：** 第 31 天起绝不中断你的 MCP 工作流，自动平滑切换至预览模式并保留共享记忆。
  - **Pro 个人版（前 3 个月 `$5/月`，之后 `$9/月`；或首年 `$59`）：** 单人双机授权（1 台台式机 + 1 台笔记本）。

完整文档：[cdxengine.com/booster_docs_en.html](https://cdxengine.com/booster_docs_en.html) · 产品主页：[cdxengine.com/booster_en.html](https://cdxengine.com/booster_en.html) · 联系支持：`support@cdxengine.com`
