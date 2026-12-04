# Security & Data Privacy Policy

## 100% Local On-Device Execution Guarantee

`cdx-code-booster` is architected from the ground up for strict developer privacy and zero external data exposure:

- **Zero Outbound Telemetry:** Source files, AST symbol slices, CI/build error logs, and shared memory notes are processed **100% locally** on your machine. Zero bytes of code or prompt history are transmitted to Cantor Labs or third-party cloud servers.
- **Zero LLM Credential Access:** `cdx-code-booster` never reads, intercepts, or requests your Anthropic, OpenAI, Cursor, GitHub, or Google API keys or OAuth tokens.
- **Local SQLite WAL Vault:** Shared cross-agent memory is stored locally in `~/.cdx_code_booster/booster_vault.sqlite` (or any custom local encrypted directory specified via `--data-dir` or `CDX_CODE_BOOSTER_DIR`).
- **Offline Ed25519 License Verification:** Commercial `CDXCB1.*` subscription keys are verified locally using asymmetric Ed25519 signatures without requiring background license-check daemons.

## Reporting a Vulnerability

If you discover a security issue in the CLI, MCP stdio server, or installer scripts, please report it privately to:

- **Email:** `support@cdxengine.com`

We acknowledge security reports within 48 hours and publish coordinated fixes promptly on PyPI.
