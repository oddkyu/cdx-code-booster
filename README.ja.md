# CDX Code Booster (`cdx-code-booster` v1.5.0)

[English](README.md) | [한국어](README.ko.md) | **日本語** | [简体中文](README.zh-CN.md)

> **1,000行超のファイル丸ごと読み込み・大量のCIエラーログ・IDE切り替え時の再説明によるトークン浪費を削減。**  
> **100%ローカル実行のASTスマートリーダー・ファイル間CoTアンカー・CIログスリマー・5大IDE対応共有メモリMCPサーバー**

[![PyPI](https://img.shields.io/pypi/v/cdx-code-booster.svg)](https://pypi.org/project/cdx-code-booster/)
[![Python](https://img.shields.io/badge/Python-3.10%E2%80%933.13-3776AB.svg?logo=python&logoColor=white)](https://pypi.org/project/cdx-code-booster/)
[![Platforms](https://img.shields.io/badge/OS-macOS%20%7C%20Linux%20%7C%20Windows-0F172A.svg)](https://cdxengine.com/booster_en.html)
[![Privacy](https://img.shields.io/badge/Privacy-100%25%20Local%20%C2%B7%20Zero%20Telemetry-059669.svg)](SECURITY.md)

![CDX Code Booster Payload Comparison](assets/booster_terminal_demo.svg)

---

## 10秒セットアップ（アカウント登録不要・APIキー不要・30日間全機能無料トライアル）

### macOS (Homebrew / Apple Silicon & Intel) ・ Linux（`PEP 668` エラーなしの `uv` 推奨）
```bash
uv tool install cdx-code-booster && cdx-code-booster --install
```
*（`pipx` の場合: `pipx install cdx-code-booster && cdx-code-booster --install`）*

### Windows または Python 仮想環境 (`venv` / `conda`)
```bash
pip install cdx-code-booster && cdx-code-booster --install
```

`cdx-code-booster --install` を実行すると、**Claude Code・Cursor・VS Code (GitHub Copilot)・OpenAI Codex CLI・Google Antigravity** の5つの環境に対して、軽量3ツール構成のMCPサーバーと自動トークン節約ルールが一括設定されます。

---

## 解決する3つの課題

| 従来のAIコーディングにおける課題 | `cdx-code-booster` v1.5.0 導入後 |
| :--- | :--- |
| **1. ファイル全体の読み込みによるコンテキスト消費:** 1つの関数を調べるために1,000行の `.py` / `.tsx` を全文読み込み、さらにimport先の行番号を探すために複数回 `grep` を実行。 | **`cdx_smart_file_read`（入力トークン約65%〜96%削減）:** ASTシンボルマップ、対象関数のピンポイント抽出、ファイル内・ファイル間の呼び出し座標（`file:Lstart-Lend`）を1ターンで返却。 |
| **2. 500行超のCI・ビルドエラーログ:** `pytest` / `vitest` / `tsc` の進捗ログや `node_modules` / `site-packages` のスタックトレースに本来の原因箇所が埋もれる。 | **`cdx_slim_log`（ログトークン約70%〜96%削減）:** 重複ログを圧縮し、**自プロジェクト内の原因ファイル・行番号**を最上部に固定表示。 |
| **3. 5時間セッション上限とIDE切り替え時の記憶リセット:** Claude Codeの上限到達後にCursorやCodexへ切り替えると、設計前提の再説明や「ボツにした実装案」の再試行が発生。 | **`cdx_agent_memory`（ローカルSQLite WAL共有メモリ）:** トピック別の履歴を自動統合（Top-9要約）し、`obsolete`（撤回済み）アプローチを隔離して全IDE間で引き継ぎ。 |

---

## 手元のマシンで5秒で再現ベンチマークを実行

```bash
python examples/reproduce_benchmark.py
```

計測出力例（Python 3.13・455行 TypeScriptモジュール + 495行 CI失敗ログでのローカル実測値）:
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

## セキュリティ・対応言語・プラン

- **100%ローカル完結（外部送信ゼロ）:** ソースコード、エラーログ、共有メモリはすべて手元のPC内（デフォルト `~/.cdx_code_booster/`）で処理され、外部サーバーへの送信やLLM APIキーの要求は一切ありません（詳細は [SECURITY.md](SECURITY.md)）。
- **対応言語:** Python (`ast`)、TypeScript / JavaScript / React（`.ts`, `.tsx`, `.jsx` Hooks / JSX呼び出しグラフ対応）、Go、Rust、C/C++、Java。
- **ワークフローを止めないライセンス設計:**
  - **30日間無料トライアル (`$0`):** インストール直後からクレジットカード・会員登録なしで全機能を利用可能。
  - **Safe Pass-Through (`$0` / 永続):** 31日目以降もMCPエラーで開発を止めず、自動的に安全なプレビューモードへ移行（共有メモリ最大25件保持）。
  - **Pro 個人プラン（初月〜3ヶ月 `$5/月` ローンチ価格、以降 `$9/月` または初年度 `$59/年`）:** 個人開発者向け `1+1` デバイス枠（デスクトップ1台 + ノートPC1台）。

詳細ドキュメント: [cdxengine.com/booster_docs_en.html](https://cdxengine.com/booster_docs_en.html) ・ 製品ページ: [cdxengine.com/booster_en.html](https://cdxengine.com/booster_en.html) ・ お問い合わせ: `support@cdxengine.com`
