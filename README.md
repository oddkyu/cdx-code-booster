# CDX Code Booster (`cdx-code-booster` v1.5.0)

**English** | [한국어](README.ko.md) | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

> **Stop Burning AI Coding Quota on 1,000-Line File Reads, Noisy CI Logs, and IDE Switches.**  
> **100% Local AST Smart Reader, Cross-File CoT Anchor, Polyglot Log Slimmer & Auto-Compacting 5-IDE Shared Memory MCP Server.**

[![PyPI](https://img.shields.io/pypi/v/cdx-code-booster.svg)](https://pypi.org/project/cdx-code-booster/)
[![Python](https://img.shields.io/badge/Python-3.10%E2%80%933.13-3776AB.svg?logo=python&logoColor=white)](https://pypi.org/project/cdx-code-booster/)
[![Platforms](https://img.shields.io/badge/OS-macOS%20%7C%20Linux%20%7C%20Windows-0F172A.svg)](https://cdxengine.com/booster_en.html)
[![IDEs](https://img.shields.io/badge/MCP-Claude%20Code%20%7C%20Cursor%20%7C%20VS%20Code%20%7C%20Codex%20%7C%20Antigravity-2563EB.svg)](https://cdxengine.com/booster_en.html)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20Local%20%C2%B7%20Zero%20Telemetry-059669.svg)](SECURITY.md)
[![oddkyu/cdx-code-booster MCP server](https://glama.ai/mcp/servers/oddkyu/cdx-code-booster/badges/score.svg)](https://glama.ai/mcp/servers/oddkyu/cdx-code-booster)
[![CDX Code Booster MCP on mcprush](https://mcprush.com/badge/cdx-code-booster-mcp/score.svg)](https://mcprush.com/to/cdx-code-booster-mcp?ref=badge)

![CDX Code Booster Payload Comparison](assets/booster_terminal_demo.svg)

---

## Open-Core Architecture (MIT MCP Server + Optional Native Pro Engine)

This repository includes a **100% standalone, zero-dependency MIT-licensed MCP JSON-RPC 2.0 server** ([`src/cdx_code_booster_mcp/`](src/cdx_code_booster_mcp/)) plus a ready-to-run [`Dockerfile`](Dockerfile):

- **Community Open-Core (MIT, built into this repo):** Runs 100% standalone and **stateless / read-only** (zero disk writes) with only the Python 3.10+ standard library (`pip install .` or `docker build -t cdx-code-booster-mcp .`), implementing `cdx_smart_file_read` (Python AST & regex symbol slicing) and `cdx_slim_log` (repetitive log deduplication + causal frame pinning).
- **Native Pro Accelerator (`pip install cdx-code-booster`):** Pre-compiled native wheels that automatically plug into the MCP interface to unlock **persistent cross-IDE `cdx_agent_memory` (auto-compacting vault & `obsolete` dead-end quarantine)**, cross-file `[CDX CoT Anchor]` call graphs, and higher compression ratios (`65%–96%`).

### Run Standalone Open-Core MCP Server (from this repo)
```bash
pip install .
cdx-code-booster-mcp
```

---

## 10-Second Pro Native Install (Zero API Keys · Zero Signup · 30-Day Full Trial)

### macOS (Homebrew / Apple Silicon & Intel) & Linux (PEP-668 Clean Install via `uv` or `pipx`)
```bash
uv tool install cdx-code-booster && cdx-code-booster --install
```
*(Or with `pipx`: `pipx install cdx-code-booster && cdx-code-booster --install`)*

### Windows / Active Python Virtualenv (`pip`)
```bash
pip install cdx-code-booster && cdx-code-booster --install
```

Running `cdx-code-booster --install` **auto-registers both the ultra-lean 3-tool MCP server and automatic quota-saving rules** across **Anthropic Claude Code, Cursor, VS Code (GitHub Copilot), OpenAI Codex CLI, and Google Antigravity** in one step.

---

## Why Developers Install CDX Code Booster

| Daily Coding Agent Bottleneck (Before) | With `cdx-code-booster` v1.5.0 (After) |
| :--- | :--- |
| **1. Full-File Context Burn:** Agents read entire 600–1,500 line `.py`/`.tsx` files plus 2–3 `grep` turns to find imported helper line bounds. | **`cdx_smart_file_read` (-65% to -96% input tokens):** Extracts structural AST symbol maps, targeted slices, and intra/cross-file `Calls`/`Callers` (`file:Lstart-Lend`) in `<30ms`. |
| **2. 500-Line CI Traceback Noise:** Verbose `pytest`/`vitest`/`tsc` progress bars and `node_modules`/`site-packages` frames bury the real bug. | **`cdx_slim_log` (-70% to -96% log tokens):** Deduplicates repetitive progress lines and pins **your project's exact `file:line` fault frame** on Line 1. |
| **3. 5-Hour Session Cap & Amnesia Across IDEs:** Switching from Claude Code to Cursor/Codex forces manual re-briefing and risks repeating reverted dead-ends. | **`cdx_agent_memory` (SQLite WAL Vault):** Auto-compacts topic revisions into a clean Top-9 handoff brief and quarantines `obsolete` dead-ends across all 5 IDEs. |

---

## Verify on Your Own Machine in 5 Seconds

Don't take benchmarks on faith — run the included reproducible benchmark locally:

```bash
python examples/reproduce_benchmark.py
```

Sample local output (measured on Python 3.13, 455-line TypeScript module + 495-line CI failure log):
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

## 3-Step Cross-IDE Session Handoff Workflow

1. **Save progress before leaving Agent A (e.g., hitting Claude Code's session limit):**
   > *"Save our current auth refactor summary and remaining TODOs to CDX memory under project `checkout-api`."*
2. **Quarantine failed/reverted experiments so the next agent never wastes tokens repeating them:**
   > *"Save an `obsolete` note to CDX memory for `checkout-api`: `[reverted]` Redis lock caused timeout under burst load."*
3. **Resume in one sentence inside Agent B (Cursor, VS Code, Codex CLI, or Antigravity):**
   > *"Recall CDX memory for project `checkout-api` and continue implementing the remaining TODOs."*

---

## Language Support, Privacy & Plans

- **Supported AST Languages:** Python (`ast`), TypeScript / JavaScript / React (`.ts`, `.tsx`, `.jsx` hooks, `memo(forwardRef)`, inner `useCallback`, JSX `<Component />` call graph), Go, Rust, C/C++, Java + automatic binary/minified bundle protection.
- **100% Local Execution:** Pre-compiled native wheels (`.so` / `.pyd`) for macOS (`arm64` & `x86_64`), Linux (`x86_64` & `aarch64`), and Windows (`amd64`) on Python `3.10`–`3.13`. Zero source code or telemetry ever leaves your machine ([SECURITY.md](SECURITY.md)).
- **Zero-Downtime Licensing:**
  - **30-Day Full Trial (`$0`):** Instant full access on install — no credit card, account, or API key required.
  - **Safe Pass-Through (`$0` forever):** On Day 31, never breaks your MCP workflow; gracefully switches to preview mode while retaining up to 25 shared memory notes.
  - **Pro Individual (`$5/mo` first 3 mos, then `$9/mo`; or `$59` first yr):** Single-developer license (`1+1`: 1 desktop + 1 laptop).

Full Documentation: [cdxengine.com/booster_docs_en.html](https://cdxengine.com/booster_docs_en.html) · Product Page: [cdxengine.com/booster_en.html](https://cdxengine.com/booster_en.html) · Support: `support@cdxengine.com`

---

## Glama MCP Server Listing & Online Inspector

Browse the `cdx-code-booster` tool schemas, check its quality score on [Glama MCP Directory](https://glama.ai/mcp/servers/oddkyu/cdx-code-booster), or inspect its 3-tool protocol online using [MCP Inspector](https://glama.ai/mcp/inspector).

<a href="https://glama.ai/mcp/servers/oddkyu/cdx-code-booster">
  <img width="380" height="200" src="https://glama.ai/mcp/servers/oddkyu/cdx-code-booster/badge" alt="CDX Code Booster MCP server" />
</a>

<!-- mcp-name: com.cdxengine/cdx-code-booster -->
<!-- mcp-name: io.github.oddkyu/cdx-code-booster -->
