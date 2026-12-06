"""
CDX Code Booster — Stateless Open-Core MCP JSON-RPC 2.0 Stdio Server (MIT License).

Runs 100% standalone and read-only using only the Python standard library, exposing:
  - `cdx_smart_file_read`
  - `cdx_slim_log`

Persistent cross-IDE `cdx_agent_memory` is exclusively provided by the sealed
native accelerator (`pip install cdx-code-booster`). If the native package is
installed and `CDX_FORCE_COMMUNITY` is not set to "1", this server delegates
automatically to the full 3-tool native MCP server.
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict, List, Optional, Tuple

from .engine import slim_log, smart_file_read

SERVER_NAME = "cdx-code-booster-mcp"
SERVER_VERSION = "1.5.0"
PROTOCOL_VERSION = "2024-11-05"

TOOL_DEFINITIONS: List[Dict[str, Any]] = [
    {
        "name": "cdx_smart_file_read",
        "description": (
            "Read a source file's structural AST symbol map (class/function line ranges) "
            "and extract targeted symbol, query, or line-range slices to save input tokens."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Absolute or relative path to the source file.",
                },
                "symbol": {
                    "type": "string",
                    "description": "Optional function, class, or method name to extract.",
                },
                "query": {
                    "type": "string",
                    "description": "Optional keyword query to slice matching code windows.",
                },
                "start_line": {
                    "type": "integer",
                    "description": "Optional 1-based start line.",
                },
                "end_line": {
                    "type": "integer",
                    "description": "Optional 1-based end line.",
                },
            },
            "required": ["file_path"],
        },
    },
    {
        "name": "cdx_slim_log",
        "description": (
            "Deduplicate verbose terminal, build, or test logs while preserving causal "
            "traceback frames and file:line error pointers."
        ),
        "inputSchema": {
            "type": "object",
            "properties": {
                "log_text": {
                    "type": "string",
                    "description": "Raw terminal, CI, or traceback log text to slim.",
                },
                "max_lines": {
                    "type": "integer",
                    "description": "Maximum number of output lines to retain (default 80).",
                },
            },
            "required": ["log_text"],
        },
    },
]


def handle_tool_call(name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
    """Dispatch an MCP tools/call invocation to the stateless Open-Core Community engine."""
    args = arguments or {}
    if name == "cdx_smart_file_read":
        return smart_file_read(
            file_path=str(args.get("file_path", "")),
            symbol=args.get("symbol"),
            query=args.get("query"),
            start_line=args.get("start_line"),
            end_line=args.get("end_line"),
        )
    if name == "cdx_slim_log":
        return slim_log(
            log_text=str(args.get("log_text", "")),
            max_lines=int(args.get("max_lines", 80)),
        )
    if name == "cdx_agent_memory":
        return {
            "status": "ERROR",
            "engine_mode": "community_open_core",
            "error": (
                "cdx_agent_memory is not included in the stateless MIT open-core server. "
                "Install the native package (`pip install cdx-code-booster`) for the "
                "auto-compacting cross-IDE memory vault."
            ),
        }
    return {"status": "ERROR", "error": f"Unknown tool: {name}"}


def handle_jsonrpc_request(request: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    """Process a single JSON-RPC 2.0 MCP message and return a response (or None for notifications)."""
    method = request.get("method")
    req_id = request.get("id")
    params = request.get("params") or {}

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        client_version = params.get("protocolVersion") or PROTOCOL_VERSION
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "protocolVersion": client_version,
                "capabilities": {"tools": {}},
                "serverInfo": {
                    "name": SERVER_NAME,
                    "version": SERVER_VERSION,
                },
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": req_id, "result": {}}

    if method == "tools/list":
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {"tools": TOOL_DEFINITIONS},
        }

    if method == "tools/call":
        tool_name = params.get("name", "")
        tool_args = params.get("arguments") or {}
        result = handle_tool_call(tool_name, tool_args)
        is_error = result.get("status") == "ERROR"
        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "result": {
                "content": [
                    {
                        "type": "text",
                        "text": json.dumps(result, ensure_ascii=False, indent=2),
                    }
                ],
                "isError": is_error,
            },
        }

    if req_id is None:
        return None

    return {
        "jsonrpc": "2.0",
        "id": req_id,
        "error": {
            "code": -32601,
            "message": f"Method not found: {method}",
        },
    }


def _read_message(stream: Any) -> Tuple[Optional[Dict[str, Any]], str]:
    """Read either a newline-delimited JSON-RPC line or a Content-Length framed message."""
    while True:
        raw_line = stream.readline()
        if not raw_line:
            return None, "jsonl"
        line = raw_line.decode("utf-8", errors="replace").strip()
        if not line:
            continue

        if line.lower().startswith("content-length:"):
            length = int(line.split(":", 1)[1].strip())
            while True:
                hdr = stream.readline()
                if not hdr or hdr in (b"\r\n", b"\n"):
                    break
            body = stream.read(length)
            return json.loads(body.decode("utf-8", errors="replace")), "lsp"

        return json.loads(line), "jsonl"


def _write_message(stream: Any, payload: Dict[str, Any], framing: str) -> None:
    encoded = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    if framing == "lsp":
        header = f"Content-Length: {len(encoded)}\r\n\r\n".encode("ascii")
        stream.write(header + encoded)
    else:
        stream.write(encoded + b"\n")
    stream.flush()


def run_community_stdio() -> int:
    """Run the standalone MIT Open-Core MCP JSON-RPC 2.0 stdio loop."""
    in_stream = sys.stdin.buffer
    out_stream = sys.stdout.buffer

    while True:
        try:
            msg, framing = _read_message(in_stream)
        except json.JSONDecodeError as exc:
            err_resp = {
                "jsonrpc": "2.0",
                "id": None,
                "error": {"code": -32700, "message": f"Parse error: {exc}"},
            }
            _write_message(out_stream, err_resp, "jsonl")
            continue
        except Exception:
            break

        if msg is None:
            break

        response = handle_jsonrpc_request(msg)
        if response is not None:
            _write_message(out_stream, response, framing)

    return 0


def main() -> int:
    """Start the CDX Code Booster MCP server over stdio."""
    force_community = os.environ.get("CDX_FORCE_COMMUNITY", "").strip() == "1"
    if not force_community:
        try:
            from cdx_code_booster.mcp_server import run_mcp_stdio

            run_mcp_stdio()
            return 0
        except ImportError:
            pass

    return run_community_stdio()


if __name__ == "__main__":
    sys.exit(main())
