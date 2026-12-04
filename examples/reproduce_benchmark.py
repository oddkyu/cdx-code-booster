# -*- coding: utf-8 -*-
"""
Reproducible 1-Second Local Benchmark for CDX Code Booster (`cdx-code-booster` v1.5+)

Run locally after installing `cdx-code-booster`:
    python examples/reproduce_benchmark.py

Measures real local latency and token payload reduction across:
  1. `cdx_smart_file_read` — 620-line TypeScript/React module with cross-file CoT call graph
  2. `cdx_slim_log`        — 520-line noisy CI test failure log with node_modules stack frames
  3. `cdx_agent_memory`    — Cross-IDE session handoff with topic deduplication & obsolete quarantine
"""
from __future__ import annotations

import os
import tempfile
import time
from cdx_code_booster import CDXCodeBoosterEngine


def _build_fixture_repo(root: str) -> tuple[str, str]:
    billing_dir = os.path.join(root, "src", "billing")
    pages_dir = os.path.join(root, "src", "pages")
    os.makedirs(billing_dir, exist_ok=True)
    os.makedirs(pages_dir, exist_ok=True)

    api_ts = os.path.join(billing_dir, "settlement_api.ts")
    with open(api_ts, "w", encoding="utf-8") as f:
        f.write(
            "export interface RefundReceipt {\n"
            "  id: string;\n"
            "  approvedCents: number;\n"
            "}\n\n"
            "export async function executeSettlementRefund(orderId: string, cents: number): Promise<RefundReceipt> {\n"
            "  if (cents <= 0) throw new Error('Invalid refund amount');\n"
            "  return { id: orderId, approvedCents: cents };\n"
            "}\n"
        )

    # 620+ line realistic TypeScript workspace module
    lines = [
        "import { executeSettlementRefund } from '../billing/settlement_api';",
        "",
    ]
    for i in range(1, 75):
        lines.extend(
            [
                f"export function formatLedgerColumn_{i:02d}(rawCents: number, currency = 'USD'): string {{",
                f"  const scaled = (rawCents / 100).toFixed(2);",
                f"  const label = `[COL-{i:02d}] ${{currency}} ${{scaled}}`;",
                "  return label.trim();",
                "}",
                "",
            ]
        )
    lines.extend(
        [
            "export async function handleConfirmOrderRefund(orderId: string, requestedCents: number) {",
            "  const normalized = Math.max(0, Math.floor(requestedCents));",
            "  const receipt = await executeSettlementRefund(orderId, normalized);",
            "  const formatted = formatLedgerColumn_01(receipt.approvedCents, 'USD');",
            "  return { ok: true, receipt, formatted };",
            "}",
            "",
        ]
    )
    workspace_tsx = os.path.join(pages_dir, "OrderRefundWorkspace.tsx")
    with open(workspace_tsx, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    # Build a 520-line noisy CI log where the true project fault is buried under library frames
    log_lines = [f"[vite:build] transforming chunk #{idx:03d} (node_modules/.vite/deps/chunk-{idx:03d}.js)..." for idx in range(1, 490)]
    log_lines.extend(
        [
            "FAIL src/pages/OrderRefundWorkspace.test.tsx",
            "TypeError: Cannot read properties of undefined (reading 'approvedCents')",
            "    at renderWithHooks (/workspace/node_modules/react-dom/cjs/react-dom.development.js:16305:18)",
            "    at beginWork (/workspace/node_modules/react-dom/cjs/react-dom.development.js:21626:16)",
            "    at handleConfirmOrderRefund (src/pages/OrderRefundWorkspace.tsx:451:38)",
            "    at processTicksAndRejections (node:internal/process/task_queues:95:5)",
        ]
    )
    return workspace_tsx, "\n".join(log_lines)


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="cdx_booster_bench_") as tmp_dir:
        vault_dir = os.path.join(tmp_dir, "vault")
        target_tsx, noisy_ci_log = _build_fixture_repo(tmp_dir)
        engine = CDXCodeBoosterEngine(data_dir=vault_dir)

        # 1. Benchmark AST Smart File Read + Cross-File CoT Anchor
        t0 = time.perf_counter()
        read_res = engine.smart_read_code(file_path=target_tsx, symbol="handleConfirmOrderRefund")
        read_ms = (time.perf_counter() - t0) * 1000.0
        m1 = read_res["metrics"]

        # 2. Benchmark Polyglot CI Error Log Slimmer
        t1 = time.perf_counter()
        log_res = engine.slim_terminal_log(raw_log=noisy_ci_log, max_output_lines=45)
        log_ms = (time.perf_counter() - t1) * 1000.0
        m2 = log_res["metrics"]

        # 3. Benchmark Auto-Compacting 5-IDE Shared Memory Relay
        t2 = time.perf_counter()
        engine.save_memory(
            mem_key="refund-refactor",
            summary="Draft v1: wired basic refund handler",
            project="demo-checkout",
            source_agent="claude-code",
        )
        engine.save_memory(
            mem_key="refund-refactor",
            summary="Verified v2: wired executeSettlementRefund + currency formatter",
            project="demo-checkout",
            source_agent="claude-code",
            status="verified",
        )
        engine.save_memory(
            mem_key="redis-lock-attempt",
            summary="[reverted] Distributed Redis lock caused test timeout under burst load",
            project="demo-checkout",
            source_agent="cursor",
            status="obsolete",
        )
        recall_res = engine.recall_memory(project="demo-checkout")
        mem_ms = (time.perf_counter() - t2) * 1000.0

        print("=" * 78)
        print("CDX Code Booster — Local Reproducible Benchmark Results")
        print("=" * 78)
        print(
            f"[1] cdx_smart_file_read : {m1['raw_tokens_est']:,} -> {m1['returned_tokens_est']:,} tokens "
            f"(-{m1['reduction_pct']:.1f}% saved | {read_ms:.2f} ms)"
        )
        print(
            f"[2] cdx_slim_log        : {m2['raw_tokens_est']:,} -> {m2['returned_tokens_est']:,} tokens "
            f"(-{m2['reduction_pct']:.1f}% saved | {log_ms:.2f} ms)"
        )
        print(
            f"[3] cdx_agent_memory    : {recall_res['count']} active note(s) recalled, "
            f"{recall_res['compaction_stats']['archived_filtered_out']} stale/reverted filtered ({mem_ms:.2f} ms)"
        )
        print("-" * 78)
        print("Extracted AST Slice & Cross-File CoT Preview:")
        for preview_line in read_res["content"].splitlines()[:8]:
            print("  " + preview_line)
        print("=" * 78)


if __name__ == "__main__":
    main()
