# CDX Code Booster (`cdx-code-booster` v1.5.0)

[English](README.md) | **한국어** | [日本語](README.ja.md) | [简体中文](README.zh-CN.md)

> **1,000줄 파일 통째 열람·500줄 에러 로그·IDE 전환 재설명으로 낭비되는 AI 코딩 쿼터를 줄이세요.**  
> **100% 로컬 AST 스마트 리더 · 파일 간 CoT 앵커 · 다국어 에러 로그 슬리머 · 5대 IDE 자동 정돈 공유 기억 MCP 서버**

![CDX Code Booster Payload Comparison](assets/booster_terminal_demo.svg)

---

## 10초 원클릭 설치 (무가입 · API 키 불필요 · 30일 전 기능 무료 체험)

### macOS (Homebrew / Apple Silicon & Intel) 및 Linux (`PEP 668` 충돌 없는 `uv` / `pipx` 권장)
```bash
uv tool install cdx-code-booster && cdx-code-booster --install
```
*(또는 `pipx install cdx-code-booster && cdx-code-booster --install`)*

### Windows 또는 활성 가상환경(`venv` / `conda`)
```bash
pip install cdx-code-booster && cdx-code-booster --install
```

`cdx-code-booster --install` 실행 즉시 **Claude Code, Cursor, VS Code (GitHub Copilot), OpenAI Codex CLI, Google Antigravity** 5대 환경에 MCP 서버와 자동 절감 규칙이 한 번에 구성됩니다.

---

## 내 PC에서 5초 만에 실측 검증하기

```bash
python examples/reproduce_benchmark.py
```

상세 개발자 문서: [cdxengine.com/booster_docs.html](https://cdxengine.com/booster_docs.html) · 제품 안내: [cdxengine.com/booster.html](https://cdxengine.com/booster.html) · 문의: `support@cdxengine.com`
