"""
Open-source Model Context Protocol (MCP) stdio entrypoint for CDX Code Booster.

Exposes three deterministic developer tools over JSON-RPC 2.0 stdio:
  - `cdx_smart_file_read`: AST symbol map, call-graph coordinates, and targeted code slices
  - `cdx_slim_log`: Repetitive terminal/CI log deduplicator preserving causal traceback frames
  - `cdx_agent_memory`: Auto-compacting cross-agent SQLite shared memory vault
"""

from __future__ import annotations

import sys


def main() -> None:
    """Start the CDX Code Booster MCP server over stdio."""
    from cdx_code_booster.mcp_server import run_mcp_stdio

    run_mcp_stdio()


if __name__ == "__main__":
    sys.exit(main() or 0)
