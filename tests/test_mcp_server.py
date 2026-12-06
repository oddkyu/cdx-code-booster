"""Standalone unit & stdio E2E tests for the MIT Open-Core MCP server."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = REPO_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from cdx_code_booster_mcp.engine import slim_log, smart_file_read
from cdx_code_booster_mcp.server import handle_jsonrpc_request, handle_tool_call


class TestOpenCoreMCPServer(unittest.TestCase):
    def test_01_initialize_and_tools_list(self):
        init_resp = handle_jsonrpc_request(
            {
                "jsonrpc": "2.0",
                "id": 1,
                "method": "initialize",
                "params": {"protocolVersion": "2024-11-05"},
            }
        )
        self.assertIsNotNone(init_resp)
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "cdx-code-booster-mcp")

        tools_resp = handle_jsonrpc_request(
            {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
        )
        names = [t["name"] for t in tools_resp["result"]["tools"]]
        self.assertEqual(names, ["cdx_smart_file_read", "cdx_slim_log"])

    def test_02_smart_file_read_ast_and_slice(self):
        target = REPO_ROOT / "src" / "cdx_code_booster_mcp" / "engine.py"
        res_map = smart_file_read(str(target))
        self.assertEqual(res_map["status"], "OK")
        self.assertEqual(res_map["engine_mode"], "community_open_core")
        self.assertGreaterEqual(res_map["symbol_count"], 5)
        self.assertIn("smart_file_read", res_map["content"])

        res_sym = smart_file_read(str(target), symbol="slim_log")
        self.assertEqual(res_sym["status"], "OK")
        self.assertIn("def slim_log", res_sym["content"])

    def test_03_slim_log_preserves_causal_frames(self):
        noisy = "\n".join(
            [f"Downloading chunk {i}/50..." for i in range(1, 51)]
            + [
                "Traceback (most recent call last):",
                '  File "app/auth.py", line 42, in verify_token',
                "ValueError: invalid signature",
            ]
        )
        res = slim_log(noisy, max_lines=40)
        self.assertEqual(res["status"], "OK")
        self.assertIn("ValueError: invalid signature", res["slimmed_log"])
        self.assertIn("app/auth.py", res["slimmed_log"])
        self.assertGreater(res["metrics"]["reduction_pct"], 40.0)

    def test_04_agent_memory_isolated_to_native_package(self):
        res = handle_tool_call("cdx_agent_memory", {"action": "recall", "project": "test"})
        self.assertEqual(res["status"], "ERROR")
        self.assertIn("pip install cdx-code-booster", res["error"])

    def test_05_stdio_subprocess_e2e(self):
        env = os.environ.copy()
        env["PYTHONPATH"] = str(SRC_DIR)
        env["CDX_FORCE_COMMUNITY"] = "1"
        messages = (
            json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
            + "\n"
            + json.dumps({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
            + "\n"
            + json.dumps(
                {
                    "jsonrpc": "2.0",
                    "id": 3,
                    "method": "tools/call",
                    "params": {
                        "name": "cdx_slim_log",
                        "arguments": {"log_text": "step 1\nstep 2\nstep 3\nRuntimeError: boom"},
                    },
                }
            )
            + "\n"
        )
        proc = subprocess.run(
            [sys.executable, "-m", "cdx_code_booster_mcp.server"],
            input=messages,
            text=True,
            capture_output=True,
            env=env,
            timeout=15,
            check=True,
        )
        lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
        self.assertEqual(len(lines), 3)
        parsed = [json.loads(ln) for ln in lines]
        self.assertEqual(parsed[0]["id"], 1)
        self.assertEqual(len(parsed[1]["result"]["tools"]), 2)
        self.assertIn("RuntimeError: boom", parsed[2]["result"]["content"][0]["text"])


if __name__ == "__main__":
    unittest.main()
