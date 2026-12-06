"""Stateless Open-Core MCP Server for CDX Code Booster (MIT License)."""

from .engine import slim_log, smart_file_read
from .server import handle_jsonrpc_request, handle_tool_call, main, run_community_stdio

__all__ = [
    "handle_jsonrpc_request",
    "handle_tool_call",
    "main",
    "run_community_stdio",
    "slim_log",
    "smart_file_read",
]
__version__ = "1.5.0"
